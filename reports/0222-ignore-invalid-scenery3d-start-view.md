# Ignore invalid Scenery3d start views

Severity: Low

`SceneInfo::loadByID()` converted `start_az_alt_fov` directly to a vector. `hasLookAtFOV()` only checked whether the FOV was nonnegative, so a `nan` FOV passed that check and was sent to `StelMovementMgr::zoomTo()`. Invalid altitude and malformed component counts were also accepted as partially zero-filled vectors.

The loader now accepts exactly three finite values, restricts altitude to [-90°, 90°] and FOV to (0°, 360°], and ignores invalid start views. Azimuth remains unrestricted because it is periodic.

The new `testSceneStartView` covers valid boundary values, malformed vectors, non-finite values, and out-of-range altitude/FOV. The test passes (4 QtTest cases), and `Scenery3d-static` builds with the change under Qt 6.11.2 / GCC 15.3.0.
