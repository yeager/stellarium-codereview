# 0486: Time out remote JSON descriptors

Severity: Low

Remote hierarchical sky-image descriptors were fetched without a timeout. If a server accepted the request but stopped responding, the descriptor remained in its downloading state and its child tiles could not load.

Use the shared 30-second network reply timeout. The existing error path clears the downloading state and marks the descriptor as failed.

Validation: `stelMain` built successfully. `testExoplanetRequestTimeout` passed 3/3 QtTest cases for the shared timeout helper used by this request.
