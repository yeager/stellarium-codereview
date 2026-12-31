# Reproducing the published catalogue

Use Python 3.9 or later from a checkout of this repository:

```sh
python3 tools/generate_catalogue.py
python3 tools/generate_catalogue.py --check
```

The first command rebuilds the README tables between the generated-section
markers. The second verifies that the committed tables match their inputs,
without modifying files. Neither command needs network access, a Stellarium
checkout, an AI account, or additional Python packages. You can delete the table
contents between the markers and regenerate them from the manifest.

For exactly the same catalogue, use the same revision of this review repository.
`BASE_REVISION` identifies the reviewed **Stellarium** revision; it does not
identify a revision of this catalogue.

## Versioned inputs

`manifest.json` contains each patch's ID, title, report path, patch path, SHA-256,
complete list of changed files, and severity (`high`, `medium`, or `low`). The
severity values were copied from the existing published README classifications;
this tooling change does not reassess them.

`series` records patch application order. The generator verifies it against the
manifest and checks the recorded upstream base against `BASE_REVISION`. It also
checks that every report exists, every patch matches its recorded checksum, and
the impacted files match the patch headers. Source files and regression-test
files are both included in the `Impacts` column.

Rows are grouped by severity, ordered by four-digit patch ID, and rendered using
the file order recorded in the manifest. There are no timestamps or environment
dependent fields. The prose outside the README markers is maintained separately
and is preserved by regeneration.

## Updating the catalogue

When adding or changing a review artifact:

1. Update its report and patch, and the corresponding manifest entry, including
   its severity, complete file list, and patch checksum.
2. Keep `series` in the same order as the manifest.
3. Run the generation and check commands above and commit their inputs together
   with the generated README.

Invalid metadata makes the generator exit with status 2. A stale README makes
`--check` exit with status 1. Success is status 0. Check mode never rewrites the
README, including when a check fails.

The generator's regression checks use temporary catalogue fixtures:

```sh
python3 -m unittest discover -s tests -p test_catalogue.py
```

## Catalogue generation and source review

This procedure reconstructs the index of the **existing, versioned findings**.
It does not rediscover defects or regenerate the prose and fixes using an AI
model. The original interactive review session, complete prompts, and model
configuration have not been archived here as a replayable workflow. Running a
new AI review would not establish that the same findings will be produced.

Checks of the patch series against the pinned source and the limits of the
recorded application tests remain documented in [TESTING.md](TESTING.md). The
catalogue checks do not build Stellarium, apply patches, or run its application
tests, and passing them does not establish that every fix is correct.
