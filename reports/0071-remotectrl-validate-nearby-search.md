# Validate Remote Control nearby-search parameters

## Defect

The OpenAPI contract marks `planet`, `latitude`, `longitude` and `radius` as required for `/api/locationsearch/nearby`. The handler converted absent or malformed numeric values with `toFloat()` and passed the resulting zero to the location search. For example, a request missing all four fields performed a search around `(0, 0)` with an empty planet name and returned a normal empty result instead of a request error. Out-of-range coordinates were also passed to the distance calculation.

## Change

Parse the four required parameters together. Reject missing or blank planet names, nonnumeric or non-finite numbers, latitude outside `[-90, 90]`, longitude outside `[-180, 180]`, and radius outside `[0, 180]`. The service returns HTTP 400 without running the search. Valid requests retain the existing search behavior.

## Verification

- Built `testRemoteControl` with Qt 6.11.2 and GCC 15.3.0.
- `QT_QPA_PLATFORM=offscreen ctest --test-dir /tmp/stellarium-review-build -R '^testRemoteControl$' --output-on-failure`: passed.
- Added parser cases for each missing field, out-of-range coordinates/radius, non-finite radius, and valid range endpoints. Invalid requests leave the output structure unchanged.
- Parser tests exercise the request parser used by the endpoint; no HTTP-level request to `LocationSearchService` is included.

No screenshot is needed for this API validation change.
