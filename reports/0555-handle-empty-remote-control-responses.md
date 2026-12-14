# Handle empty Remote Control service responses

**Severity: Low**

## Defect

When an API service returns an empty response, `APIController::applyAPIResponse()` sends a fallback HTTP 500 response with `lastPart=true`, then writes the empty service response with `lastPart=true` again. `HttpResponse::write()` asserts that the response has not already ended, so this path aborts debug builds. An empty `APIServiceResponse` is the documented invalid default.

## Fix

Return after sending the fallback response.

## Validation

Built `testRemoteControl` and ran `testEmptyApiResponse`; it passed and verified a single completed HTTP 500 response containing the fallback text.
