# Reject truncated spherical polygon streams

**Severity: Low**

`SphericalPolygon::deserialize()` returned a polygon after `QDataStream` failed to read its serialized data. A stream containing only the polygon type tag therefore produced a non-null region with invalid polygon data.

The deserializer now returns a null region when the stream status is not `QDataStream::Ok`. A regression test covers the truncated input.

Validation: the regression test failed before the fix because the region was non-null; after the fix, the test passed. The `testStelSphereGeometry` CTest target passed (1/1).
