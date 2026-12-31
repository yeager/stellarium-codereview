"""Exercise catalogue regeneration and failures using temporary metadata only."""
from contextlib import redirect_stderr, redirect_stdout
import hashlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest

spec = importlib.util.spec_from_file_location(
    'catalogue', Path(__file__).resolve().parents[1] / 'tools/generate_catalogue.py')
catalogue = importlib.util.module_from_spec(spec)
spec.loader.exec_module(catalogue)


class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        (self.root / 'patches').mkdir()
        (self.root / 'reports').mkdir()
        (self.root / 'BASE_REVISION').write_text('recorded-base\n')
        self.entries = []
        for identifier, severity, files in [
            ('0001', 'low', ['src/one.cpp']),
            ('0002', 'high', ['src/two.cpp', 'tests/testTwo.cpp']),
        ]:
            text = ''.join(f'diff --git a/{name} b/{name}\n'
                           f'--- a/{name}\n+++ b/{name}\n' for name in files)
            patch = f'patches/{identifier}.patch'
            report = f'reports/{identifier}.md'
            (self.root / patch).write_text(text)
            (self.root / report).write_text('Recorded review\n')
            self.entries.append(dict(id=identifier, title=f'Review {identifier}',
                                     patch=patch, report=report,
                                     sha256=hashlib.sha256(text.encode()).hexdigest(),
                                     files=files, severity=severity))
        self.save_manifest()
        (self.root / 'series').write_text(''.join(e['patch'] + '\n' for e in self.entries))
        (self.root / 'README.md').write_text(
            'Manual introduction\n' + catalogue.BEGIN + '\nstale\n' + catalogue.END + '\nManual footer\n')

    def save_manifest(self):
        (self.root / 'manifest.json').write_text(json.dumps(
            dict(base_revision='recorded-base', patches=self.entries)))

    def run_command(self, *args):
        with redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            return catalogue.main(list(args), root=self.root)

    def test_regeneration_preserves_prose_and_includes_test_files(self):
        self.assertEqual(self.run_command(), 0)
        text = (self.root / 'README.md').read_text()
        self.assertTrue(text.startswith('Manual introduction\n'))
        self.assertTrue(text.endswith('\nManual footer\n'))
        self.assertIn('### High (1)', text)
        self.assertIn('### Medium (0)', text)
        self.assertIn('### Low (1)', text)
        self.assertIn('`src/two.cpp`<br>`tests/testTwo.cpp`', text)
        self.assertLess(text.index('| 0002 |'), text.index('| 0001 |'))
        self.assertEqual(self.run_command(), 0)
        self.assertEqual((self.root / 'README.md').read_text(), text)

    def test_check_reports_drift_without_writing(self):
        original = (self.root / 'README.md').read_bytes()
        self.assertEqual(self.run_command('--check'), 1)
        self.assertEqual((self.root / 'README.md').read_bytes(), original)
        self.assertEqual(self.run_command(), 0)
        generated = (self.root / 'README.md').read_bytes()
        self.assertEqual(self.run_command('--check'), 0)
        self.assertEqual((self.root / 'README.md').read_bytes(), generated)

    def test_bad_metadata_does_not_replace_catalogue(self):
        original = (self.root / 'README.md').read_bytes()
        for key, value in [('severity', 'unknown'), ('files', ['src/incorrect.cpp']),
                           ('sha256', 'incorrect'), ('report', 'reports/missing.md'),
                           ('id', '0001')]:
            with self.subTest(key=key):
                previous = self.entries[1][key]
                self.entries[1][key] = value
                self.save_manifest()
                self.assertEqual(self.run_command(), 2)
                self.assertEqual((self.root / 'README.md').read_bytes(), original)
                self.entries[1][key] = previous

    def test_missing_markers_are_rejected(self):
        (self.root / 'README.md').write_text('Handwritten catalogue without markers\n')
        self.assertEqual(self.run_command(), 2)


if __name__ == '__main__':
    unittest.main()
