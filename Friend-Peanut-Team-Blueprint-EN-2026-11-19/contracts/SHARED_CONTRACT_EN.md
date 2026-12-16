# Shared Flutter / .NET Contract

contracts/openapi.v1.json is the machine-readable HTTP contract. feature-registry.json supplies feature ownership and traceability. This is a design contract with 245 operations, not an implemented API. Mayar owns the API contract and Ayman reviews Flutter compatibility. Any change updates the shared source and affected client/tests/diagrams together.

## Fixed rules

- Base path /api/v1; JSON camelCase; UUID identifiers; UTC timestamps; date for business dates; decimal and bigint version values serialized as strings. Flutter must not use binary floating point for money or stock.
- Same-origin opaque HttpOnly Secure session cookie, a separate pre-authentication challenge cookie and CSRF on POST/PUT mutations. Fetch /auth/csrf on bootstrap. Do not use JWT in localStorage. API failures return 401/403 rather than login-page redirects. Development CORS uses explicit origins and credentials.
- Business commands require Idempotency-Key. /auth/* uses short-lived one-time challenges and OTP anti-replay; /users/{id}/reset-password uses version, CSRF and session revocation. Never cache secret authentication/reset bodies or cookies. Disabling an account or changing authorization invalidates sessions.
- Send the entity version for modifications/state transitions. Do not invent a version for an operational command with no versioned entity. No arbitrary status PATCH and no modifying posted history.
- documents.id is the shared typed-header/API id. Original stored status remains POSTED after reversal; display effectiveStatus, which may be REVERSED.
- Pagination defaults to 25 with a maximum of 100. Sorting is stable and includes an id tie-breaker. Filters can narrow the caller's scope but never expand it.
- /me/permissions drives action visibility; every server request rechecks current action and resource authorization. Do not trust role, warehouseId or deviceId from a request body as authorization facts.
- scope.all is an explicit scope grant, not an action grant. No user_scopes does not mean all warehouses. movement_type_policy, document_scope and recent_mfa are server-side policy aliases, not client-supplied permissions.
- movement_type_policy requires stock.opening for opening and stock.transfer for transfers. Manufacturing/harvest/sales source-owned stock documents are controlled by the owning workflow. Generic direct posting returns OWNED_BY_SOURCE_DOCUMENT for those links, including sourceDocumentId/productionStageId. Show such documents without independent edit/post controls.
- Negative stock requires StockPostingCommand.negativeStockOverrideRequested=true, stock.allow_negative, a nonempty reason and audit. The default is false even for a user with the permission. A reason alone is not an override request.
- policy_owner_scope maps financial keys to finance.manage, user-access keys to users.manage, and other settings to settings.manage, together with policy.approve. Confirm decision owners before grants. An Approved decision cannot activate unimplemented behavior or a disabled CHECK constraint automatically.
- Use Problem Details type/title/status/detail/instance with code/messageAr/traceId and optional errors. The UI branches on code and displays messageAr for the Arabic product. Do not expose exceptions, stack traces or secrets.
- Creation returns 201; validation 422; version/state/idempotency/policy conflict 409; authentication 401; authorization 403. A consistently documented concealment policy may return 404 for an out-of-scope identifier.
- Exactly 15 account slots, four read-only operating warehouses and two factories. No public endpoint creates a sixteenth account. Changes to remoteAccess or unitStatus require explicit permission, validation and approved policy; use allowlisted DTOs.
- Document creation includes documentDate and an optional reason. Server-derived documentNo, postedBy, snapshots and conversionFactor are never trusted from the client.
- reportKey is a closed list. Export reuses the screen's filters and scope and rechecks permissions. Defend CSV/XLSX against spreadsheet-formula injection. A pending valuation is null with POLICY_PENDING, not a fabricated zero.

## Error example

```json
{"type":"https://bos.example.internal/problems/concurrent-update","title":"Conflict","status":409,"code":"CONCURRENT_UPDATE","messageAr":"<approved Arabic product message>","traceId":"trace-opaque"}
```

The angle-bracket message is a documentation placeholder, not a production localization. Core codes include VALIDATION_FAILED, FORBIDDEN_SCOPE, REMOTE_ACCESS_DENIED, DEVICE_NOT_APPROVED, INVALID_TRANSITION, DOCUMENT_POSTED, CONCURRENT_UPDATE, IDEMPOTENCY_CONFLICT, INSUFFICIENT_STOCK, UNIT_PENDING, UNBALANCED_ENTRY, POLICY_PENDING and FEATURE_DISABLED. The same operations, schemas and security requirements as the validated baseline are preserved byte-for-byte in OpenAPI.
