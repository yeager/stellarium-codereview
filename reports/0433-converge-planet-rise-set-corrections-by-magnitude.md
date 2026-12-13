# Converge planet rise and set corrections by magnitude

**Severity: Medium**

`Planet::getClosestRTSTime()` stopped its rise and set refinement loops when the correction was positive and greater than ten seconds. A negative correction therefore ended refinement immediately, even when its magnitude exceeded the stated tolerance. For a Sun-like target near the June solstice at latitude 59.3°, starting 90.72 seconds after the analytic rise estimate, the first correction is −90.38 seconds and the next is −0.337 seconds. The old condition exits after the first correction, leaving an event estimate about 90 seconds off.

The loops now continue while the absolute correction exceeds ten seconds. The existing five-iteration guard remains in place.

Validation: source review, `tests/runtime/planet-rise-set-correction.py`, and a numerical reproduction using sidereal rate `2π / 0.99726957` rad/day, solar RA rate `0.9856°/day`, declination `+23.4°`, and rise altitude `−0.83°` confirmed a first correction of −90.382565 seconds followed by −0.337465 seconds. The standalone regression script reproduces the old one-iteration exit and confirms the corrected loop stops after the second iteration. The project test target could not be rebuilt because an unrelated existing error in `SearchDialog.cpp` blocks `stelMain` compilation (`StelJsonParser::writeAtomically` is undeclared).
