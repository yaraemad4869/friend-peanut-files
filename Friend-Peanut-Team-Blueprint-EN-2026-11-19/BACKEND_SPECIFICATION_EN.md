# Friend Peanut Backend Specification

Owners: Mayar, Yara and Emad. This independent implementation specification covers all 128 reference features, including cross-cutting invariants and operational tasks that do not justify a separate endpoint. It is generated from the same English feature registry as the Flutter specification and sprint plan.

## Solution structure

```text
backend/
  FriendPeanut.sln
  Directory.Build.props
  Directory.Packages.props
  src/
    FriendPeanut.Domain/
    FriendPeanut.Application/
    FriendPeanut.Infrastructure/
    FriendPeanut.WebApi/
  tests/
    FriendPeanut.DomainTests/
    FriendPeanut.ArchitectureTests/
    FriendPeanut.IntegrationTests/
    FriendPeanut.ApiTests/
    FriendPeanut.AcceptanceTests/
```

Domain uses the BCL only. Application references Domain; Infrastructure implements Application ports; WebApi composes HTTP and infrastructure at the composition root. Architecture tests reject forbidden project references. Pin and justify EF Core/Npgsql, FluentValidation, Serilog and test dependencies. MediatR and automatic mapping are not required when simple interfaces and explicit mappings are clearer.

## Execution rules

Domain owns invariants; Application coordinates authorization, transactions, idempotency and ordered locks. Endpoints do not call DbContext directly. Batch persistence once per unit of work. Propagate CancellationToken and avoid sync-over-async. Read-only queries use AsNoTracking, DTO projection, deterministic sorting, scope filters and pageSize <= 100. Parameterize lock SQL. Background jobs create appropriate scopes rather than retaining request-scoped DbContexts.

Create documents and their typed headers atomically using the same documents.id. Accept documentDate but not client-invented status, posting identity, historical snapshots or computed totals. Factory stage posting writes stock effects once; closing the order does not post those effects again. Journals balance exactly and settlements lock funding/open-item rows. Source-owned stock documents are controlled by their owning workflow.

Use protected opaque session/pre-auth cookies and CSRF. MFA verification/recovery/reset never logs or caches secrets. Provide step-up MFA for protected operations. Revoke sessions on relevant account/role/scope/device changes. Resolve VPN identity through the trusted adapter and fail closed on unverifiable identity.

The schema/dictionary define persistence and OpenAPI defines all request/response contracts. Requests use explicit whitelists. SQL files in this design pack are a tested baseline; reviewed EF migrations become the implementation deployment path. Do not disable integrity triggers to make an import or test pass.

## Use-case pattern

Typed request -> validation -> current actor/action/resource policy -> domain behavior -> transaction/ports -> DTO or classified Problem Details. Audit business changes in the same transaction. Keep handlers focused when a feature has several commands/queries. Reauthorize idempotent replays. Verify concurrency and SQL behavior on PostgreSQL and record actual evidence rather than treating existing files as completed features.

## Feature-by-feature implementation

## UI-01 Arabic RTL interface

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S0**. Use case: `UC-UI-01`. Acceptance: `AT-UI-01`.

Requirement: Provide Arabic headings, fields, tables and navigation with correct bidirectional handling of text, numbers and Latin item codes.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

No separate implementation file on this side; apply the requirement through the shared components.

Acceptance: Verify a screen, table and printed document containing Arabic, numbers and Latin codes without clipping or incorrect ordering.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-01`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-02 Navigation sidebar

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S0**. Use case: `UC-UI-02`. Acceptance: `AT-UI-02`.

Requirement: Provide a persistent right-side navigation shell for the home page, notifications, settings and user profile.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

No separate implementation file on this side; apply the requirement through the shared components.

Acceptance: Each navigation destination is reachable once, and the current destination is clearly identified.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-02`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-03 Home page and five business sections

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-UI-03`. Acceptance: `AT-UI-03`.

Requirement: After authentication, show Agriculture, Manufacturing, Inventory, Finance and Reports. Use the current permission profile to hide inaccessible sections.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `authenticated`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `role_permissions`, `user_roles`, `user_scopes`

Contract operations:

- `GET /api/v1/me/permissions` — `getMyPermissions`; request `none`; response `PermissionProfile`; success 200; permission `self`.

Planned paths:

- `contracts/openapi.v1.json`

Acceptance: A warehouse user sees only permitted sections, and the backend rejects a direct request to an unauthorized section.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-03`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-04 Consistent section identity

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S0**. Use case: `UC-UI-04`. Acceptance: `AT-UI-04`.

Requirement: Use consistent visual identities for the five business sections while keeping document states understandable without relying on color alone.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

No separate implementation file on this side; apply the requirement through the shared components.

Acceptance: The same section retains its visual identity, and status remains distinguishable using text or another accessible indication.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-04`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-05 Real connection status

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-UI-05`. Acceptance: `AT-UI-05`.

Requirement: Show a persistent connection indicator driven by the canonical liveness/readiness endpoints. Distinguish API reachability from authenticated data readiness.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

- `GET /api/v1/health/live` — `getLiveness`; request `none`; response `HealthStatus`; success 200; permission `public`.
- `GET /api/v1/health/ready` — `getReadiness`; request `none`; response `HealthStatus`; success 200; permission `authenticated`.

Planned paths:

- `backend/src/FriendPeanut.WebApi/Health/HealthEndpoints.cs`

Acceptance: Disconnecting the network changes the indicator and reports a failed save without displaying false success.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-05`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-06 Search and filters

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-UI-06`. Acceptance: `AT-UI-06`.

Requirement: Support text search and applicable date, warehouse, factory, item and status filters. Normalize Arabic search text consistently while retaining original display names.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `resource_policy`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `item_aliases`, `items`

Contract operations:

- `GET /api/v1/items/search` — `searchItemAliases`; request `none`; response `ItemsDto`; success 200; permission `items.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Common/Pagination/PagedQuery.cs`

Acceptance: Approved alternative spellings find the same item, and screen results and exports apply the same filters and scope.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-06`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-07 Printing and report export

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-UI-07`. Acceptance: `AT-UI-07`.

Requirement: Print documents and reports, and export authorized reports to CSV and XLSX with the same filters and access scope.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `*.print / *.export`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents/{id}/print` — `printStockDocument`; request `none`; response `binary`; success 200; permission `stock.print`.
- `GET /api/v1/reports/{reportKey}/export` — `exportReport`; request `none`; response `binary`; success 200; permission `reports.export AND report_permission`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ExportReports/ExportReportsHandler.cs`

Acceptance: The output matches the selected filters and permitted scope, and Arabic text renders correctly.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-07`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-08 Permission-aware actions

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-UI-08`. Acceptance: `AT-UI-08`.

Requirement: Display create, edit, submit, approve, post and reverse actions according to the current permission profile and document state. The backend must independently enforce authorization.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `action_policy`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `role_permissions`, `user_roles`, `user_scopes`

Contract operations:

- `GET /api/v1/me/permissions` — `getMyPermissions`; request `none`; response `PermissionProfile`; success 200; permission `self`.

Planned paths:

- `backend/src/FriendPeanut.WebApi/Authorization/PermissionAuthorizationHandler.cs`

Acceptance: A direct request for a hidden or unauthorized action is rejected without changing business data.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-08`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## UI-09 Arabic user-facing errors

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S0**. Use case: `UC-UI-09`. Acceptance: `AT-UI-09`.

Requirement: Return a stable error code and the canonical Problem Details messageAr field for user-facing explanations. The working documentation is English; the product interface remains Arabic.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

- `backend/src/FriendPeanut.WebApi/Middleware/ProblemDetailsMiddleware.cs`

Acceptance: An issue above available stock returns INSUFFICIENT_STOCK and an appropriate Arabic message without exposing internal exceptions.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-UI-09`.

Source: C p. 3; B p. 12,17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-01 Login and logout

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-01`. Acceptance: `AT-AUTH-01`.

Requirement: Authenticate with a username and password through the server-managed authentication flow. Logout revokes the session and prevents reuse.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `public`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_challenges`, `auth_sessions`, `login_attempts`

Contract operations:

- `GET /api/v1/auth/csrf` — `getCsrfToken`; request `none`; response `CsrfToken`; success 200; permission `public`.
- `POST /api/v1/auth/login` — `login`; request `LoginRequest`; response `AuthStep`; success 200; permission `public`.
- `POST /api/v1/auth/logout` — `logout`; request `EmptyRequest`; response `None`; success 204; permission `authenticated`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/AuthenticateUser/AuthenticateUserCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/AuthenticateUser/AuthenticateUserHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/AuthenticateUser/AuthenticateUserValidator.cs`

Acceptance: After logout, protected requests using the former session fail.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-01`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-02 Mandatory first password change

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-02`. Acceptance: `AT-AUTH-02`.

Requirement: Require a newly provisioned or administratively reset account to change its password before normal application access.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `self`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_challenges`, `auth_sessions`

Contract operations:

- `POST /api/v1/auth/change-password` — `changePassword`; request `ChangePasswordRequest`; response `AuthStep`; success 200; permission `challenge_or_self`.
- `POST /api/v1/users/{id}/reset-password` — `adminResetPassword`; request `AdminPasswordResetRequest`; response `AppUsersDto`; success 200; permission `users.manage AND recent_mfa`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/ChangeFirstPassword/ChangeFirstPasswordCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ChangeFirstPassword/ChangeFirstPasswordHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ChangeFirstPassword/ChangeFirstPasswordValidator.cs`

Acceptance: A user cannot open inventory or another protected module before completing the required password change.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-02`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-03 Account status management

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-03`. Acceptance: `AT-AUTH-03`.

Requirement: Manage Active, Inactive and Locked states. Preallocate exactly 15 account slots and activate only approved pilot users.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_sessions`, `user_devices`

Contract operations:

- `GET /api/v1/users` — `listUsers`; request `none`; response `AppUsersDto`; success 200; permission `users.manage`.
- `POST /api/v1/users/{id}/status` — `setUserStatus`; request `AccountStatusCommand`; response `AppUsersDto`; success 200; permission `users.manage`.
- `POST /api/v1/users/{id}/remote-access` — `setRemoteAccess`; request `RemoteAccessCommand`; response `PermissionProfile`; success 200; permission `users.manage`.
- `POST /api/v1/users/{id}/reset-password` — `adminResetPassword`; request `AdminPasswordResetRequest`; response `AppUsersDto`; success 200; permission `users.manage AND recent_mfa`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/ManageAccountStatus/ManageAccountStatusCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ManageAccountStatus/ManageAccountStatusHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ManageAccountStatus/ManageAccountStatusValidator.cs`

Acceptance: Deactivating an active account invalidates its access and sessions immediately.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-03`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-04 Account lockout and login history

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-04`. Acceptance: `AT-AUTH-04`.

Requirement: Lock an account after five consecutive failed attempts under the approved unlock policy. Record successful and failed attempts with restricted security metadata.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage (view log)`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_challenges`, `auth_sessions`, `login_attempts`

Contract operations:

- `POST /api/v1/auth/login` — `login`; request `LoginRequest`; response `AuthStep`; success 200; permission `public`.
- `POST /api/v1/users/{id}/status` — `setUserStatus`; request `AccountStatusCommand`; response `AppUsersDto`; success 200; permission `users.manage`.
- `GET /api/v1/login-attempts` — `listLoginAttempts`; request `none`; response `LoginAttemptsDto`; success 200; permission `users.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/LockAccountAndLoginHistory/LockAccountAndLoginHistoryCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/LockAccountAndLoginHistory/LockAccountAndLoginHistoryHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/LockAccountAndLoginHistory/LockAccountAndLoginHistoryValidator.cs`

Acceptance: The fifth consecutive failure locks the account; the documented unlock process and audit history are verified before handover.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-04`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-05 TOTP multifactor authentication

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-05`. Acceptance: `AT-AUTH-05`.

Requirement: Implement real authenticator enrollment, verification, recovery and replay prevention. Require MFA for sensitive privileges and external access.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `self / users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `auth_challenges`, `auth_sessions`, `mfa_credentials`, `mfa_recovery_codes`

Contract operations:

- `POST /api/v1/auth/mfa/setup` — `setupMfa`; request `MfaSetupRequest`; response `MfaSetupResponse`; success 200; permission `challenge_or_self`.
- `POST /api/v1/auth/mfa/verify` — `verifyMfa`; request `MfaCodeRequest`; response `AuthStep`; success 200; permission `challenge`.
- `POST /api/v1/auth/mfa/recover` — `recoverMfa`; request `RecoveryRequest`; response `AuthStep`; success 200; permission `challenge`.
- `POST /api/v1/auth/mfa/recovery-codes` — `regenerateRecoveryCodes`; request `EmptyRequest`; response `RecoveryCodes`; success 200; permission `self_and_recent_mfa`.
- `POST /api/v1/auth/mfa/step-up` — `stepUpMfa`; request `StepUpRequest`; response `AuthStep`; success 200; permission `self`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/EnrollAndVerifyMfa/EnrollAndVerifyMfaCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/EnrollAndVerifyMfa/EnrollAndVerifyMfaHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/EnrollAndVerifyMfa/EnrollAndVerifyMfaValidator.cs`

Acceptance: A user holding a sensitive privilege cannot complete the protected workflow using only a password or an expired verification code.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-05`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-06 Session management and revocation

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-06`. Acceptance: `AT-AUTH-06`.

Requirement: List authorized session metadata and allow administrative revocation. Revoke sessions when an account is locked, deactivated or otherwise invalidated.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `auth_sessions`

Contract operations:

- `POST /api/v1/auth/logout` — `logout`; request `EmptyRequest`; response `None`; success 204; permission `authenticated`.
- `POST /api/v1/users/{id}/sessions/revoke` — `revokeUserSessions`; request `RevisionCommand`; response `None`; success 204; permission `users.manage`.
- `GET /api/v1/users/{id}/sessions` — `listUserSessions`; request `none`; response `AuthSessionsDto`; success 200; permission `users.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/RevokeSessions/RevokeSessionsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/RevokeSessions/RevokeSessionsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/RevokeSessions/RevokeSessionsValidator.cs`

Acceptance: A revoked device session fails on its next request rather than remaining usable until the session expiry time.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-06`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-07 Roles and action permissions

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-07`. Acceptance: `AT-AUTH-07`.

Requirement: Maintain assignable roles and distinct read, create, edit, submit, approve, post, reverse, print and export permissions.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_sessions`, `permissions`, `role_permissions`, `roles`, `user_roles`, `user_scopes`

Contract operations:

- `GET /api/v1/me/permissions` — `getMyPermissions`; request `none`; response `PermissionProfile`; success 200; permission `self`.
- `POST /api/v1/users/{id}/roles` — `setUserRoles`; request `IdList`; response `PermissionProfile`; success 200; permission `users.manage`.
- `GET /api/v1/permissions` — `listPermissions`; request `none`; response `PermissionsDto`; success 200; permission `users.manage`.
- `GET /api/v1/roles` — `listRoles`; request `none`; response `RolesDto`; success 200; permission `users.manage`.
- `GET /api/v1/roles/{id}` — `getRoles`; request `none`; response `RolesDto`; success 200; permission `users.manage`.
- `POST /api/v1/roles` — `createRoles`; request `RolesRequest`; response `RolesDto`; success 201; permission `users.manage`.
- `PUT /api/v1/roles/{id}` — `updateRoles`; request `RolesUpdateRequest`; response `RolesDto`; success 200; permission `users.manage`.
- `POST /api/v1/roles/{id}/permissions` — `setRolePermissions`; request `IdList`; response `RolesDto`; success 200; permission `users.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/ManageRoles/ManageRolesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ManageRoles/ManageRolesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ManageRoles/ManageRolesValidator.cs`

Acceptance: Changing a role changes backend authorization decisions; access to a section does not automatically grant every action.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-07`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-08 Warehouse, factory and department scope

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-08`. Acceptance: `AT-AUTH-08`.

Requirement: Restrict resource access by the approved warehouse, factory or department scope across reads, writes, reports and exports.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `role_permissions`, `user_roles`, `user_scopes`

Contract operations:

- `GET /api/v1/me/permissions` — `getMyPermissions`; request `none`; response `PermissionProfile`; success 200; permission `self`.
- `POST /api/v1/users/{id}/scopes` — `setUserScopes`; request `ScopeAssignment`; response `PermissionProfile`; success 200; permission `users.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/EnforceScopes/EnforceScopesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/EnforceScopes/EnforceScopesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/EnforceScopes/EnforceScopesValidator.cs`

Acceptance: An officer scoped to the peeling warehouse cannot retrieve an Al Oweinat document by supplying its identifier directly.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-08`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AUTH-09 Factory operator assignments

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-09`. Acceptance: `AT-AUTH-09`.

Requirement: Assign Factory 1 or Factory 2 operating privileges to existing accounts within the fixed 15 slots. Management must approve operator identities.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `app_users`, `factories`, `role_permissions`, `user_roles`, `user_scopes`

Contract operations:

- `GET /api/v1/me/permissions` — `getMyPermissions`; request `none`; response `PermissionProfile`; success 200; permission `self`.
- `GET /api/v1/users` — `listUsers`; request `none`; response `AppUsersDto`; success 200; permission `users.manage`.
- `POST /api/v1/users/{id}/roles` — `setUserRoles`; request `IdList`; response `PermissionProfile`; success 200; permission `users.manage`.
- `GET /api/v1/factories` — `listFactories`; request `none`; response `FactoriesDto`; success 200; permission `mfg.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/AssignFactoryOperators/AssignFactoryOperatorsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/AssignFactoryOperators/AssignFactoryOperatorsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/AssignFactoryOperators/AssignFactoryOperatorsValidator.cs`

Acceptance: Assigning an operator creates no sixteenth account and does not automatically grant access to the other factory.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-09`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## AUTH-10 Individual main-user permissions

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-10`. Acceptance: `AT-AUTH-10`.

Requirement: Do not assume the three main users have identical powers. Their detailed permission matrix requires approval, with read-only access as the provisional baseline.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `users.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `app_users`, `role_permissions`, `user_roles`, `user_scopes`

Contract operations:

- `GET /api/v1/me/permissions` — `getMyPermissions`; request `none`; response `PermissionProfile`; success 200; permission `self`.
- `GET /api/v1/users` — `listUsers`; request `none`; response `AppUsersDto`; success 200; permission `users.manage`.
- `POST /api/v1/users/{id}/roles` — `setUserRoles`; request `IdList`; response `PermissionProfile`; success 200; permission `users.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/ConfigureMainUsers/ConfigureMainUsersCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ConfigureMainUsers/ConfigureMainUsersHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/ConfigureMainUsers/ConfigureMainUsersValidator.cs`

Acceptance: After approval, test the permissions and scopes of each main user independently.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-10`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## AUTH-11 My profile and security settings

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S1**. Use case: `UC-AUTH-11`. Acceptance: `AT-AUTH-11`.

Requirement: Show the current user's name, roles and scopes, and provide the approved password and MFA self-service workflows.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `self`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_challenges`

Contract operations:

- `POST /api/v1/auth/change-password` — `changePassword`; request `ChangePasswordRequest`; response `AuthStep`; success 200; permission `challenge_or_self`.
- `GET /api/v1/me` — `getMe`; request `none`; response `AppUsersDto`; success 200; permission `self`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Identity/GetMyProfile/GetMyProfileQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/GetMyProfile/GetMyProfileHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Identity/GetMyProfile/GetMyProfileValidator.cs`

Acceptance: A user changes only their own security settings and cannot enlarge their assigned scope through the profile interface.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AUTH-11`.

Source: C p. 4; B p. 10,12,17,18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-01 Item master catalog

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-01`. Acceptance: `AT-MD-01`.

Requirement: Maintain unique codes, Arabic names, aliases, categories, grades, types, approved units, buying/selling/manufacturing flags, lot tracking, status and notes.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`

Contract operations:

- `GET /api/v1/items` — `listItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `GET /api/v1/items/{id}` — `getItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `POST /api/v1/items` — `createItems`; request `ItemsRequest`; response `ItemsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/items/{id}` — `updateItems`; request `ItemsUpdateRequest`; response `ItemsDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ManageItems/ManageItemsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageItems/ManageItemsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageItems/ManageItemsValidator.cs`

Acceptance: Reject duplicate item codes and preserve a separate code for each approved physical item and grade.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-01`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-02 Item category hierarchy

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-02`. Acceptance: `AT-MD-02`.

Requirement: Represent export-sorted, locally sorted, Baladi, NC, seed, Rojekt, peeled, roasted, by-product and packaging groups according to approved catalog data.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `item_categories`

Contract operations:

- `GET /api/v1/item-categories` — `listItemCategories`; request `none`; response `ItemCategoriesDto`; success 200; permission `items.view`.
- `GET /api/v1/item-categories/{id}` — `getItemCategories`; request `none`; response `ItemCategoriesDto`; success 200; permission `items.view`.
- `POST /api/v1/item-categories` — `createItemCategories`; request `ItemCategoriesRequest`; response `ItemCategoriesDto`; success 201; permission `items.manage`.
- `PUT /api/v1/item-categories/{id}` — `updateItemCategories`; request `ItemCategoriesUpdateRequest`; response `ItemCategoriesDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ListItemCategories/ListItemCategoriesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ListItemCategories/ListItemCategoriesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ListItemCategories/ListItemCategoriesValidator.cs`

Acceptance: The category hierarchy matches the approved groups and contains no invented Rojekt grades.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-02`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-03 Alternative item-name search

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-03`. Acceptance: `AT-MD-03`.

Requirement: Resolve approved Arabic alternative spellings to the same item identifier, code, history and balance.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `item_aliases`, `items`

Contract operations:

- `POST /api/v1/items/{id}/aliases` — `addItemAlias`; request `ItemAliasRequest`; response `ItemAliasesDto`; success 200; permission `items.manage`.
- `GET /api/v1/items/search` — `searchItemAliases`; request `none`; response `ItemsDto`; success 200; permission `items.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/SearchItemAliases/SearchItemAliasesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/SearchItemAliases/SearchItemAliasesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/SearchItemAliases/SearchItemAliasesValidator.cs`

Acceptance: Searching either approved spelling returns the same item rather than creating another item or balance.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-03`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-04 Separate similar item identities

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-04`. Acceptance: `AT-MD-04`.

Requirement: Keep peeled grades 1, 2 and 3 distinct from roasted grades 1, 2 and 3. Keep red skin distinct from shell and other by-products.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`

Contract operations:

- `GET /api/v1/items` — `listItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `GET /api/v1/items/{id}` — `getItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `POST /api/v1/items` — `createItems`; request `ItemsRequest`; response `ItemsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/items/{id}` — `updateItems`; request `ItemsUpdateRequest`; response `ItemsDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/SeparateItemIdentities/SeparateItemIdentitiesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/SeparateItemIdentities/SeparateItemIdentitiesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/SeparateItemIdentities/SeparateItemIdentitiesValidator.cs`

Acceptance: Posting roasted grade 1 does not change peeled grade 1 or either shell/skin balance.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-04`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-05 Create approved seed items

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-05`. Acceptance: `AT-MD-05`.

Requirement: Allow an authorized user to add a seed item after all mandatory catalog and unit information is complete.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`

Contract operations:

- `GET /api/v1/items` — `listItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `GET /api/v1/items/{id}` — `getItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `POST /api/v1/items` — `createItems`; request `ItemsRequest`; response `ItemsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/items/{id}` — `updateItems`; request `ItemsUpdateRequest`; response `ItemsDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/CreateSeedItem/CreateSeedItemCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/CreateSeedItem/CreateSeedItemHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/CreateSeedItem/CreateSeedItemValidator.cs`

Acceptance: A valid new seed item can be selected in a document, while an unauthorized user cannot create it.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-05`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-06 Hold unapproved Rojekt grades

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-06`. Acceptance: `AT-MD-06`.

Requirement: Keep the Rojekt category available without fabricating grades, items or opening balances before management approval.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `item_categories`, `items`

Contract operations:

- `GET /api/v1/items` — `listItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `GET /api/v1/items/{id}` — `getItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `POST /api/v1/items` — `createItems`; request `ItemsRequest`; response `ItemsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/items/{id}` — `updateItems`; request `ItemsUpdateRequest`; response `ItemsDto`; success 200; permission `items.manage`.
- `GET /api/v1/item-categories` — `listItemCategories`; request `none`; response `ItemCategoriesDto`; success 200; permission `items.view`.
- `GET /api/v1/item-categories/{id}` — `getItemCategories`; request `none`; response `ItemCategoriesDto`; success 200; permission `items.view`.
- `POST /api/v1/item-categories` — `createItemCategories`; request `ItemCategoriesRequest`; response `ItemCategoriesDto`; success 201; permission `items.manage`.
- `PUT /api/v1/item-categories/{id}` — `updateItemCategories`; request `ItemCategoriesUpdateRequest`; response `ItemCategoriesDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/HoldRojektGrades/HoldRojektGradesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/HoldRojektGrades/HoldRojektGradesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/HoldRojektGrades/HoldRojektGradesValidator.cs`

Acceptance: The category remains empty of invented grades and clearly indicates its pending decision.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-06`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## MD-07 Deactivate items with history

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-07`. Acceptance: `AT-MD-07`.

Requirement: Deactivate items that have transaction history instead of deleting them, preserving references and reporting integrity.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`

Contract operations:

- `POST /api/v1/items/{id}/deactivate` — `deactivateItem`; request `RevisionCommand`; response `ItemsDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/DeactivateItem/DeactivateItemCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/DeactivateItem/DeactivateItemHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/DeactivateItem/DeactivateItemValidator.cs`

Acceptance: Deleting a historically used item fails, while deactivation retains all existing transactions.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-07`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-08 Four fixed operating warehouses

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-08`. Acceptance: `AT-MD-08`.

Requirement: Use exactly four operating warehouses: Al Oweinat, Sorting Factory, Peeling Factory and Packaging Materials. Expose a read-only warehouse list.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `warehouses.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `warehouses`

Contract operations:

- `GET /api/v1/warehouses` — `listWarehouses`; request `none`; response `WarehousesDto`; success 200; permission `warehouses.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ListWarehouses/ListWarehousesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ListWarehouses/ListWarehousesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ListWarehouses/ListWarehousesValidator.cs`

Acceptance: The database, selectors and reports expose the same four approved warehouses and no fifth warehouse.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-08`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-09 Units and quantity conversion

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-09`. Acceptance: `AT-MD-09`.

Requirement: Use 1 TON = 1000 KG for mass items. Preserve entered units and the conversion factor snapshot, and keep the approved base quantity in KG for mass materials.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `items.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `unit_conversions`, `units`

Contract operations:

- `GET /api/v1/units` — `listUnits`; request `none`; response `UnitsDto`; success 200; permission `items.view`.
- `GET /api/v1/units/{id}` — `getUnits`; request `none`; response `UnitsDto`; success 200; permission `items.view`.
- `POST /api/v1/units` — `createUnits`; request `UnitsRequest`; response `UnitsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/units/{id}` — `updateUnits`; request `UnitsUpdateRequest`; response `UnitsDto`; success 200; permission `items.manage`.
- `GET /api/v1/unit-conversions` — `listUnitConversions`; request `none`; response `UnitConversionsDto`; success 200; permission `items.view`.
- `GET /api/v1/unit-conversions/{id}` — `getUnitConversions`; request `none`; response `UnitConversionsDto`; success 200; permission `items.view`.
- `POST /api/v1/unit-conversions` — `createUnitConversions`; request `UnitConversionsRequest`; response `UnitConversionsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/unit-conversions/{id}` — `updateUnitConversions`; request `UnitConversionsUpdateRequest`; response `UnitConversionsDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ConvertQuantity/ConvertQuantityCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ConvertQuantity/ConvertQuantityHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ConvertQuantity/ConvertQuantityValidator.cs`

Acceptance: Entering 2.5 TON produces exactly 2500.000 KG without floating-point drift.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-09`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-10 Block pending packaging units

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-10`. Acceptance: `AT-MD-10`.

Requirement: Block posting for packaging and other items with unapproved units. Do not invent a bag weight or force non-mass items into KG.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `items`, `units`

Contract operations:

- `GET /api/v1/items` — `listItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `GET /api/v1/items/{id}` — `getItems`; request `none`; response `ItemsDto`; success 200; permission `items.view`.
- `POST /api/v1/items` — `createItems`; request `ItemsRequest`; response `ItemsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/items/{id}` — `updateItems`; request `ItemsUpdateRequest`; response `ItemsDto`; success 200; permission `items.manage`.
- `GET /api/v1/units` — `listUnits`; request `none`; response `UnitsDto`; success 200; permission `items.view`.
- `GET /api/v1/units/{id}` — `getUnits`; request `none`; response `UnitsDto`; success 200; permission `items.view`.
- `POST /api/v1/units` — `createUnits`; request `UnitsRequest`; response `UnitsDto`; success 201; permission `items.manage`.
- `PUT /api/v1/units/{id}` — `updateUnits`; request `UnitsUpdateRequest`; response `UnitsDto`; success 200; permission `items.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/HoldPendingUnits/HoldPendingUnitsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/HoldPendingUnits/HoldPendingUnitsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/HoldPendingUnits/HoldPendingUnitsValidator.cs`

Acceptance: Return UNIT_PENDING before changing stock and do not substitute an arbitrary weight for a bag or other unresolved unit.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-10`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## MD-11 Unified customers and suppliers

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-11`. Acceptance: `AT-MD-11`.

Requirement: Maintain one party record with its code, name, roles, contacts, address, tax data and status. A party can be both customer and supplier.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `parties.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `parties`

Contract operations:

- `GET /api/v1/parties` — `listParties`; request `none`; response `PartiesDto`; success 200; permission `parties.manage`.
- `GET /api/v1/parties/{id}` — `getParties`; request `none`; response `PartiesDto`; success 200; permission `parties.manage`.
- `POST /api/v1/parties` — `createParties`; request `PartiesRequest`; response `PartiesDto`; success 201; permission `parties.manage`.
- `PUT /api/v1/parties/{id}` — `updateParties`; request `PartiesUpdateRequest`; response `PartiesDto`; success 200; permission `parties.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ManageParties/ManagePartiesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageParties/ManagePartiesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageParties/ManagePartiesValidator.cs`

Acceptance: Assign both roles to one party without duplicating the record or losing historical documents.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-11`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-12 Cost centers

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-12`. Acceptance: `AT-MD-12`.

Requirement: Define approved agricultural, manufacturing, transport and other cost centers, and link recorded expenses to them.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `cost_centers`

Contract operations:

- `GET /api/v1/cost-centers` — `listCostCenters`; request `none`; response `CostCentersDto`; success 200; permission `finance.view`.
- `GET /api/v1/cost-centers/{id}` — `getCostCenters`; request `none`; response `CostCentersDto`; success 200; permission `finance.view`.
- `POST /api/v1/cost-centers` — `createCostCenters`; request `CostCentersRequest`; response `CostCentersDto`; success 201; permission `finance.manage`.
- `PUT /api/v1/cost-centers/{id}` — `updateCostCenters`; request `CostCentersUpdateRequest`; response `CostCentersDto`; success 200; permission `finance.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ManageCostCenters/ManageCostCentersCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageCostCenters/ManageCostCentersHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageCostCenters/ManageCostCentersValidator.cs`

Acceptance: An expense references a valid cost center without activating an unapproved allocation policy.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-12`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## MD-13 Lots and batches

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S1**. Use case: `UC-MD-13`. Acceptance: `AT-MD-13`.

Requirement: Create item-linked lots at receipt or production and retain their identity through balances and traceability. Resolve untracked items through the canonical system lot rule.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `lots`

Contract operations:

- `GET /api/v1/lots` — `listLots`; request `none`; response `LotsDto`; success 200; permission `stock.view`.
- `GET /api/v1/lots/{id}` — `getLots`; request `none`; response `LotsDto`; success 200; permission `stock.view`.
- `POST /api/v1/lots` — `createLots`; request `LotsRequest`; response `LotsDto`; success 201; permission `stock.create`.
- `PUT /api/v1/lots/{id}` — `updateLots`; request `LotsUpdateRequest`; response `LotsDto`; success 200; permission `stock.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/MasterData/ManageLots/ManageLotsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageLots/ManageLotsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/MasterData/ManageLots/ManageLotsValidator.cs`

Acceptance: A lot cannot be associated with another item, and its receipts, production and issues remain traceable without mixing identities.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-MD-13`.

Source: C p. 5; B p. 7-10,12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-01 Opening stock balances

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-01`. Acceptance: `AT-INV-01`.

Requirement: Record the item, warehouse, lot, entered quantity, unit, known value and opening date through an approved opening document. Responsible entry and approval roles remain a management decision.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.opening`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/PostOpeningBalance/PostOpeningBalanceCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/PostOpeningBalance/PostOpeningBalanceHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/PostOpeningBalance/PostOpeningBalanceValidator.cs`

Acceptance: A new item starts without stock; opening stock has no effect before posting and is not duplicated on retry.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-01`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## INV-02 Purchase receipt

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-02`. Acceptance: `AT-INV-02`.

Requirement: Record purchased stock using linked purchase and stock receipt documents with supplier provenance.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/ReceivePurchase/ReceivePurchaseCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReceivePurchase/ReceivePurchaseHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReceivePurchase/ReceivePurchaseValidator.cs`

Acceptance: Posting the receipt increases stock once and retains the supplier/source reference.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-02`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-03 Harvest receipt

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-03`. Acceptance: `AT-INV-03`.

Requirement: Link harvested quantity to the season, work unit, item, lot and receiving warehouse.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `harvest_receipts`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `GET /api/v1/agri/harvest-receipts` — `listHarvestReceipts`; request `none`; response `HarvestReceiptsDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/harvest-receipts/{id}` — `getHarvestReceipts`; request `none`; response `HarvestReceiptsDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/harvest-receipts` — `createHarvestReceipts`; request `HarvestReceiptsRequest`; response `HarvestReceiptsDto`; success 201; permission `agri.harvest`.
- `PUT /api/v1/agri/harvest-receipts/{id}` — `updateHarvestReceipts`; request `HarvestReceiptsUpdateRequest`; response `HarvestReceiptsDto`; success 200; permission `agri.harvest`.
- `POST /api/v1/agri/harvest-receipts/{id}/submit` — `submitHarvestReceipt`; request `RevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.submit`.
- `POST /api/v1/agri/harvest-receipts/{id}/approve` — `approveHarvestReceipt`; request `RevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.approve`.
- `POST /api/v1/agri/harvest-receipts/{id}/reject` — `rejectHarvestReceipt`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.approve`.
- `POST /api/v1/agri/harvest-receipts/{id}/cancel` — `cancelHarvestReceipt`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.create`.
- `POST /api/v1/agri/harvest-receipts/{id}/post` — `postHarvestReceipt`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.post`.
- `POST /api/v1/agri/harvest-receipts/{id}/reverse` — `reverseHarvestReceipt`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/ReceiveHarvest/ReceiveHarvestCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReceiveHarvest/ReceiveHarvestHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReceiveHarvest/ReceiveHarvestValidator.cs`

Acceptance: The same harvest is not added once by Agriculture and again independently by Inventory.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-03`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-04 Production receipt

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-04`. Acceptance: `AT-INV-04`.

Requirement: Generate actual production output receipts through the owning manufacturing posting workflow and its destination warehouse.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `system`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/ReceiveProduction/ReceiveProductionCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReceiveProduction/ReceiveProductionHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReceiveProduction/ReceiveProductionValidator.cs`

Acceptance: If any required output fails, the entire posting, including raw-material issues, rolls back.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-04`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-05 Production material issue

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-05`. Acceptance: `AT-INV-05`.

Requirement: Issue raw material from an identified warehouse and lot to a specific production order through the owning workflow.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/IssueProduction/IssueProductionCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/IssueProduction/IssueProductionHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/IssueProduction/IssueProductionValidator.cs`

Acceptance: The order-linked issue is not repeated by a second automatic issue when the order is posted or closed.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-05`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-06 Agricultural input issue

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-06`. Acceptance: `AT-INV-06`.

Requirement: Issue seeds or fertilizer to a stage within a work unit with an explicit agricultural source reference.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_stage_inputs`, `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `POST /api/v1/agri/stages/{id}/inputs` — `issueAgriculturalInput`; request `AgriInputRequest`; response `StockDocumentView`; success 200; permission `agri.manage AND stock.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/IssueAgriculture/IssueAgricultureCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/IssueAgriculture/IssueAgricultureHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/IssueAgriculture/IssueAgricultureValidator.cs`

Acceptance: The stage issue reduces the same Al Oweinat stock balance and is linked to stage input and cost records once.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-06`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-07 Sales stock issue

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-07`. Acceptance: `AT-INV-07`.

Requirement: Issue goods against a sales document and validate stock availability before posting.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/IssueSales/IssueSalesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/IssueSales/IssueSalesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/IssueSales/IssueSalesValidator.cs`

Acceptance: A sale above available stock is rejected without a partial issue or an incorrect balance reduction.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-07`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-08 Atomic warehouse transfer

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S3**. Use case: `UC-INV-08`. Acceptance: `AT-INV-08`.

Requirement: Use one transfer document to subtract from the source and add to the destination in a single transaction.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.transfer`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/TransferStock/TransferStockCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/TransferStock/TransferStockHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/TransferStock/TransferStockValidator.cs`

Acceptance: A successful transfer preserves total quantity; a destination failure restores the source through transaction rollback.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-08`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-09 Purchase and sales returns

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S3**. Use case: `UC-INV-09`. Acceptance: `AT-INV-09`.

Requirement: Determine the correct issue/receipt direction from the return type and link the return to its original document. Validate cumulative returned quantities.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/ReturnStock/ReturnStockCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReturnStock/ReturnStockHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReturnStock/ReturnStockValidator.cs`

Acceptance: Reject a return exceeding the original eligible quantity after previous returns are included.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-09`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-10 Physical stock count

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S3**. Use case: `UC-INV-10`. Acceptance: `AT-INV-10`.

Requirement: Capture a reference snapshot, enter actual counts and create an approved adjustment workflow for differences. Handle intervening movements under the documented cutoff rule.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.count`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_count_lines`, `stock_counts`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `GET /api/v1/stock-counts` — `listStockCounts`; request `none`; response `StockCountsDto`; success 200; permission `stock.view`.
- `GET /api/v1/stock-counts/{id}` — `getStockCounts`; request `none`; response `StockCountsDto`; success 200; permission `stock.view`.
- `POST /api/v1/stock-counts` — `createStockCounts`; request `StockCountsRequest`; response `StockCountsDto`; success 201; permission `stock.count`.
- `PUT /api/v1/stock-counts/{id}` — `updateStockCounts`; request `StockCountsUpdateRequest`; response `StockCountsDto`; success 200; permission `stock.count`.
- `PUT /api/v1/stock-counts/{id}/lines` — `setStockCountLines`; request `StockCountLinesRequest`; response `StockCountsDto`; success 200; permission `stock.count`.
- `POST /api/v1/stock-counts/{id}/finalize` — `finalizeStockCount`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.count`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/FinalizeStockCount/FinalizeStockCountCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/FinalizeStockCount/FinalizeStockCountHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/FinalizeStockCount/FinalizeStockCountValidator.cs`

Acceptance: Movements during counting do not produce duplicate or stale adjustments, and the reference cutoff is visible.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-10`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-11 Stock adjustments

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S3**. Use case: `UC-INV-11`. Acceptance: `AT-INV-11`.

Requirement: Correct stock using a reasoned, authorized adjustment document rather than editing a balance cell.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.adjust`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_count_lines`, `stock_counts`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/stock-counts/{id}/finalize` — `finalizeStockCount`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.count`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/AdjustStock/AdjustStockCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/AdjustStock/AdjustStockHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/AdjustStock/AdjustStockValidator.cs`

Acceptance: Every balance correction has a source document, reason and approval; editing a displayed cell cannot directly change stock.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-11`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-12 Intermediate-product stock movement

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-12`. Acceptance: `AT-INV-12`.

Requirement: Receive and later issue Nesba only for the STORED path, preserving item, lot and source-stage identity.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents` — `createStockDocument`; request `StockDocumentRequest`; response `StockDocumentView`; success 201; permission `stock.create AND movement_type_policy`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/MoveIntermediateStock/MoveIntermediateStockCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/MoveIntermediateStock/MoveIntermediateStockHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/MoveIntermediateStock/MoveIntermediateStockValidator.cs`

Acceptance: DIRECT creates no artificial intermediate stock, while STORED creates correctly linked receipt and issue movements.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-12`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-13 Reverse posted stock documents

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S3**. Use case: `UC-INV-13`. Acceptance: `AT-INV-13`.

Requirement: Create a new inverse document after checking permissions, availability and downstream dependencies. Preserve the original posted document unchanged.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.reverse`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents/{id}/reverse` — `reverseStockDocument`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/ReverseStockDocument/ReverseStockDocumentCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReverseStockDocument/ReverseStockDocumentHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/ReverseStockDocument/ReverseStockDocumentValidator.cs`

Acceptance: Reversing a transfer reverses both sides atomically, and a second reversal of the same original is rejected.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-13`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-14 Document approval and posting lifecycle

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-14`. Acceptance: `AT-INV-14`.

Requirement: Use DRAFT, SUBMITTED, APPROVED and POSTED transitions, with rejection/cancellation before posting and a separate reversal after posting.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.submit / approve / post`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `PUT /api/v1/stock-documents/{id}` — `updateStockDocument`; request `StockDocumentUpdateRequest`; response `StockDocumentView`; success 200; permission `stock.create AND draft_only`.
- `POST /api/v1/stock-documents/{id}/submit` — `submitStockDocument`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.submit`.
- `POST /api/v1/stock-documents/{id}/approve` — `approveStockDocument`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/stock-documents/{id}/reject` — `rejectStockDocument`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/stock-documents/{id}/cancel` — `cancelStockDocument`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.create`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/stock-documents/{id}/reverse` — `reverseStockDocument`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/TransitionStockDocument/TransitionStockDocumentCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/TransitionStockDocument/TransitionStockDocumentHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/TransitionStockDocument/TransitionStockDocumentValidator.cs`

Acceptance: Reject posting directly from a draft and record the actor and time of each authorized transition.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-14`.

Source: C p. 6; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-15 Stock availability and negative-stock exception

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-15`. Acceptance: `AT-INV-15`.

Requirement: Reject issues above availability by default. An exception requires an explicit override request, stock.allow_negative, a nonempty reason and an audit event.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.allow_negative`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/EnforceAvailability/EnforceAvailabilityCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/EnforceAvailability/EnforceAvailabilityHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/EnforceAvailability/EnforceAvailabilityValidator.cs`

Acceptance: Twenty concurrent issues cannot consume more than available stock without an explicitly authorized and recorded exception.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-15`.

Source: C p. 7; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-16 Idempotent posting

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-16`. Acceptance: `AT-INV-16`.

Requirement: Prevent double-clicks and network retries from creating a second stock effect. Bind the key to the user, concrete route and request hash.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `document_reversals`, `documents`, `posting_batches`, `stock_balances`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `POST /api/v1/stock-documents/{id}/submit` — `submitStockDocument`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.submit`.
- `POST /api/v1/stock-documents/{id}/approve` — `approveStockDocument`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/stock-documents/{id}/reject` — `rejectStockDocument`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/stock-documents/{id}/cancel` — `cancelStockDocument`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.create`.
- `POST /api/v1/stock-documents/{id}/post` — `postStockDocument`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/stock-documents/{id}/reverse` — `reverseStockDocument`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/EnforceIdempotency/EnforceIdempotencyCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/EnforceIdempotency/EnforceIdempotencyHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/EnforceIdempotency/EnforceIdempotencyValidator.cs`

Acceptance: The same document and request key produce one committed effect even when identical requests arrive concurrently.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-16`.

Source: C p. 7; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-17 Current stock balances

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-17`. Acceptance: `AT-INV-17`.

Requirement: Show balances by item, warehouse and lot under the user's permitted scope and applicable filters.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `items`, `lots`, `stock_balances`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock/balances` — `getStockBalances`; request `none`; response `StockBalancesDto`; success 200; permission `stock.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/GetStockBalances/GetStockBalancesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/GetStockBalances/GetStockBalancesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/GetStockBalances/GetStockBalancesValidator.cs`

Acceptance: The ledger aggregate, stored balance cache and displayed report reconcile for the same scope and point in time.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-17`.

Source: C p. 7; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-18 Item movement ledger

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S2**. Use case: `UC-INV-18`. Acceptance: `AT-INV-18`.

Requirement: Show each signed movement, document reference and running balance with deterministic ordering and pagination.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock/ledger` — `getStockLedger`; request `none`; response `StockLedgerEntriesDto`; success 200; permission `stock.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/GetStockLedger/GetStockLedgerQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/GetStockLedger/GetStockLedgerHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/GetStockLedger/GetStockLedgerValidator.cs`

Acceptance: Opening, movement and closing balances remain correct across pages, including movements before the selected period.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-18`.

Source: C p. 7; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-19 Document printing

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S3**. Use case: `UC-INV-19`. Acceptance: `AT-INV-19`.

Requirement: Print each approved document layout with its identifier, effective status, historical snapshots and relevant details.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.print`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `stock_document_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/stock-documents` — `listStockDocuments`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}` — `getStockDocument`; request `none`; response `StockDocumentView`; success 200; permission `stock.view`.
- `GET /api/v1/stock-documents/{id}/print` — `printStockDocument`; request `none`; response `binary`; success 200; permission `stock.print`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/PrintStockDocument/PrintStockDocumentCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/PrintStockDocument/PrintStockDocumentHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/PrintStockDocument/PrintStockDocumentValidator.cs`

Acceptance: The print reflects historical values and clearly distinguishes the original posted document from its reversal.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-19`.

Source: C p. 7; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## INV-20 Document attachments

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S3**. Use case: `UC-INV-20`. Acceptance: `AT-INV-20`.

Requirement: Attach approved images or files, such as scanned delivery notes, using validated size/type/signature rules and controlled storage.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `document_attachments`

Contract operations:

- `POST /api/v1/documents/{id}/attachments` — `uploadAttachment`; request `multipart`; response `DocumentAttachmentsDto`; success 200; permission `stock.create AND document_scope`.
- `GET /api/v1/documents/{id}/attachments/{attachmentId}` — `downloadAttachment`; request `none`; response `binary`; success 200; permission `stock.view AND document_scope`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Inventory/AttachDocument/AttachDocumentCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/AttachDocument/AttachDocumentHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Inventory/AttachDocument/AttachDocumentValidator.cs`

Acceptance: Downloading an attachment requires access to its parent document, and allowed sizes and file types are documented and tested.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-INV-20`.

Source: C p. 7; B p. 5-6,10-12,15-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F1-01 Create a sorting production order

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-01`. Acceptance: `AT-F1-01`.

Requirement: Capture the order number, factory, date, responsible operator, raw inputs, stages, outputs, losses, destination, costs, state and notes.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/CreateSortingOrder/CreateSortingOrderCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/CreateSortingOrder/CreateSortingOrderHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/CreateSortingOrder/CreateSortingOrderValidator.cs`

Acceptance: Save a complete draft with valid raw-material and warehouse references without changing stock.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-01`.

Source: C p. 8; B p. 12-13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F1-02 Sorting raw-material inputs

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-02`. Acceptance: `AT-F1-02`.

Requirement: Identify each input by its actual item code, source warehouse, lot, quantity, unit, available cost information and operating date.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_inputs`, `production_orders`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/inputs` — `addProductionInputs`; request `ProductionInputsRequest`; response `ProductionInputsDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingInputs/RecordSortingInputsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingInputs/RecordSortingInputsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingInputs/RecordSortingInputsValidator.cs`

Acceptance: Reject a lot outside the user's permitted warehouse or an issue above available quantity.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-02`.

Source: C p. 8; B p. 12-13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F1-03 Multiple sorting outputs

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-03`. Acceptance: `AT-F1-03`.

Requirement: Record the approved export grades, local grades and actual by-products as independent item and lot lines.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_outputs`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/outputs` — `addProductionOutputs`; request `ProductionOutputsRequest`; response `ProductionOutputsDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingOutputs/RecordSortingOutputsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingOutputs/RecordSortingOutputsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingOutputs/RecordSortingOutputsValidator.cs`

Acceptance: Producing two export grades and shell creates separate balances linked to the same production order.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-03`.

Source: C p. 8; B p. 12-13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F1-04 Sorting material reconciliation

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-04`. Acceptance: `AT-F1-04`.

Requirement: Compare external input with final outputs, approved losses, closing work in progress and unexplained differences. Require a reason and approval for unresolved differences.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.approve`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_inputs`, `production_losses`, `production_orders`, `production_outputs`, `production_stages`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{id}/reconciliation` — `getProductionReconciliation`; request `none`; response `Reconciliation`; success 200; permission `mfg.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/ReconcileSortingOrder/ReconcileSortingOrderCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/ReconcileSortingOrder/ReconcileSortingOrderHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/ReconcileSortingOrder/ReconcileSortingOrderValidator.cs`

Acceptance: The example of 40000 input against 37300, 1200 and 800 identifies a 700 KG difference instead of marking the order reconciled.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-04`.

Source: C p. 8; B p. 12-13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F1-05 Sorting loss tracking

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-05`. Acceptance: `AT-F1-05`.

Requirement: Record loss quantity and percentage for each run while distinguishing impurities and reusable intermediate material.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_losses`, `production_orders`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/losses` — `addProductionLosses`; request `ProductionLossesRequest`; response `ProductionLossesDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingLoss/RecordSortingLossCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingLoss/RecordSortingLossHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingLoss/RecordSortingLossValidator.cs`

Acceptance: Use a stated percentage denominator and do not automatically classify reusable Dosh or Nesba as final loss.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-05`.

Source: C p. 8; B p. 12-13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F1-06 Recorded sorting costs

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-06`. Acceptance: `AT-F1-06`.

Requirement: Record labor, energy, equipment and additional costs against the order. Allocation across outputs remains subject to accountant approval.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `production_costs`, `production_orders`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/costs` — `addProductionCosts`; request `ProductionCostsRequest`; response `ProductionCostsDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingCosts/RecordSortingCostsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingCosts/RecordSortingCostsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSortingCosts/RecordSortingCostsValidator.cs`

Acceptance: Save recorded costs without applying a relative-sales-value allocation or another unapproved method.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-06`.

Source: C p. 8; B p. 12-13. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## F1-07 Atomic sorting production posting

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S4**. Use case: `UC-F1-07`. Acceptance: `AT-F1-07`.

Requirement: Use the common posting service to issue inputs and receive actual outputs atomically through the manufacturing workflow.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.post`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `production_orders`, `production_stages`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{id}/submit` — `submitProductionOrder`; request `RevisionCommand`; response `ActionResult`; success 200; permission `mfg.submit`.
- `POST /api/v1/production-orders/{id}/approve` — `approveProductionOrder`; request `RevisionCommand`; response `ActionResult`; success 200; permission `mfg.approve`.
- `POST /api/v1/production-orders/{id}/reject` — `rejectProductionOrder`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `mfg.approve`.
- `POST /api/v1/production-orders/{id}/cancel` — `cancelProductionOrder`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{id}/post` — `postProductionOrder`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `mfg.post`.
- `POST /api/v1/production-orders/{id}/reverse` — `reverseProductionOrder`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `mfg.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/PostSortingOrder/PostSortingOrderCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/PostSortingOrder/PostSortingOrderHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/PostSortingOrder/PostSortingOrderValidator.cs`

Acceptance: A retry or line failure creates neither a duplicate material issue nor production received without the corresponding inputs.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F1-07`.

Source: C p. 8; B p. 12-13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-01 Select the exact peeling raw-item code

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-01`. Acceptance: `AT-F2-01`.

Requirement: Select approved raw grades and types by their actual item code, avoiding confusion with roasted or final peeled products.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `production_inputs`, `production_orders`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/inputs` — `addProductionInputs`; request `ProductionInputsRequest`; response `ProductionInputsDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/SelectPeelingRawItem/SelectPeelingRawItemCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/SelectPeelingRawItem/SelectPeelingRawItemHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/SelectPeelingRawItem/SelectPeelingRawItemValidator.cs`

Acceptance: A user selects an approved raw code, and a similar display name cannot substitute another item identity.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-01`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## F2-02 Oven stage

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-02`. Acceptance: `AT-F2-02`.

Requirement: Record stage input, output, loss quantity/percentage, date, labor, energy, equipment costs and notes.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_stages`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordOvenStage/RecordOvenStageCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordOvenStage/RecordOvenStageHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordOvenStage/RecordOvenStageValidator.cs`

Acceptance: 5000 KG input and 4750 KG output yield 250 KG loss and a 5 percent stage-loss rate.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-02`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-03 Peeling machine stage

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-03`. Acceptance: `AT-F2-03`.

Requirement: Record only actual approved outputs, including roasted grades, distinct shell/skin/by-products and Nesba. Keep the machine identity separate from the rejected output item.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_stages`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordPeelingStage/RecordPeelingStageCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordPeelingStage/RecordPeelingStageHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordPeelingStage/RecordPeelingStageValidator.cs`

Acceptance: Reconcile actual outputs with input without treating the machine's name as a stock item.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-03`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-04 Direct Nesba routing

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-04`. Acceptance: `AT-F2-04`.

Requirement: Pass Nesba directly to second sorting as an internal material-flow link without receiving it into warehouse stock.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_inputs`, `production_orders`, `production_outputs`, `production_stages`, `stock_documents`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/outputs` — `addProductionOutputs`; request `ProductionOutputsRequest`; response `ProductionOutputsDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{id}/post` — `postProductionStage`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `mfg.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RouteNesbaDirect/RouteNesbaDirectCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RouteNesbaDirect/RouteNesbaDirectHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RouteNesbaDirect/RouteNesbaDirectValidator.cs`

Acceptance: The DIRECT path creates no artificial Nesba stock receipt or issue.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-04`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-05 Stored Nesba routing

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-05`. Acceptance: `AT-F2-05`.

Requirement: Receive Nesba as a traceable intermediate item and issue it later for second sorting through the owning stage workflow.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_inputs`, `production_orders`, `production_outputs`, `production_stages`, `stock_documents`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/outputs` — `addProductionOutputs`; request `ProductionOutputsRequest`; response `ProductionOutputsDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{id}/post` — `postProductionStage`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `mfg.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RouteNesbaStored/RouteNesbaStoredCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RouteNesbaStored/RouteNesbaStoredHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RouteNesbaStored/RouteNesbaStoredValidator.cs`

Acceptance: The actual receipt precedes the issue and is not fabricated only when the overall order closes.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-05`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-06 Explicit Nesba path selection

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-06`. Acceptance: `AT-F2-06`.

Requirement: Require an explicit DIRECT or STORED selection for the relevant production flow; do not select a default path silently.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_stages`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/SelectNesbaPath/SelectNesbaPathCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/SelectNesbaPath/SelectNesbaPathHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/SelectNesbaPath/SelectNesbaPathValidator.cs`

Acceptance: The stage cannot post before its Nesba path has been explicitly selected.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-06`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-07 Second sorting

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-07`. Acceptance: `AT-F2-07`.

Requirement: Separate rejected Zalat from reusable recovered peanuts, and record actual quantities and justified loss.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_outputs`, `production_stages`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/outputs` — `addProductionOutputs`; request `ProductionOutputsRequest`; response `ProductionOutputsDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSecondSort/RecordSecondSortCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSecondSort/RecordSecondSortHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordSecondSort/RecordSecondSortValidator.cs`

Acceptance: Nesba input equals recorded second-sort outputs plus documented loss; the rejected item is not confused with the machine name.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-07`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-08 Recovered-product reprocessing

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-08`. Acceptance: `AT-F2-08`.

Requirement: Create a new order linked to a recovered source output, its lot and the exact quantity allocated under a lock.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_outputs`, `reprocessing_links`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{id}/reprocess` — `createReprocessingOrder`; request `ReprocessRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/CreateReprocessingOrder/CreateReprocessingOrderCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/CreateReprocessingOrder/CreateReprocessingOrderHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/CreateReprocessingOrder/CreateReprocessingOrderValidator.cs`

Acceptance: Cumulative reprocessing allocations cannot exceed the recovered quantity and cannot create a reference cycle.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-08`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-09 Prevent intermediate double counting

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-09`. Acceptance: `AT-F2-09`.

Requirement: Treat Nesba and recovered peanuts as intermediate flows rather than counting them again alongside the final goods that consume them.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `production_inputs`, `production_losses`, `production_orders`, `production_outputs`, `production_stages`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/outputs` — `addProductionOutputs`; request `ProductionOutputsRequest`; response `ProductionOutputsDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{id}/submit` — `submitProductionOrder`; request `RevisionCommand`; response `ActionResult`; success 200; permission `mfg.submit`.
- `POST /api/v1/production-orders/{id}/approve` — `approveProductionOrder`; request `RevisionCommand`; response `ActionResult`; success 200; permission `mfg.approve`.
- `POST /api/v1/production-orders/{id}/reject` — `rejectProductionOrder`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `mfg.approve`.
- `POST /api/v1/production-orders/{id}/cancel` — `cancelProductionOrder`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{id}/post` — `postProductionOrder`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `mfg.post`.
- `POST /api/v1/production-orders/{id}/reverse` — `reverseProductionOrder`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `mfg.reverse`.
- `POST /api/v1/production-orders/{orderId}/stages/{id}/post` — `postProductionStage`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `mfg.post`.
- `GET /api/v1/production-orders/{id}/reconciliation` — `getProductionReconciliation`; request `none`; response `Reconciliation`; success 200; permission `mfg.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/PreventDoubleCounting/PreventDoubleCountingCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/PreventDoubleCounting/PreventDoubleCountingHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/PreventDoubleCounting/PreventDoubleCountingValidator.cs`

Acceptance: A final production report does not add both consumed intermediates and their resulting final output as separate final production.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-09`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-10 Production and reprocessing chain

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-10`. Acceptance: `AT-F2-10`.

Requirement: Show original orders, stages, intermediate flows, recovered quantities and reprocessing orders as one traceable chain.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `reprocessing_links`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{id}/chain` — `getProductionChain`; request `none`; response `ProductionChain`; success 200; permission `mfg.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/GetProductionChain/GetProductionChainQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/GetProductionChain/GetProductionChainHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/GetProductionChain/GetProductionChainValidator.cs`

Acceptance: Trace final output back through reprocessing to its original raw material and lot.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-10`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-11 Stage and order reconciliation

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-11`. Acceptance: `AT-F2-11`.

Requirement: Reconcile each stage's input, output and loss before its approval, then reconcile the complete order without double counting.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.approve`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_inputs`, `production_losses`, `production_orders`, `production_outputs`, `production_stages`, `stock_documents`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `GET /api/v1/production-orders/{orderId}/stages` — `listProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{orderId}/stages/{id}` — `getProductionStages`; request `none`; response `ProductionStagesDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders/{orderId}/stages` — `createProductionStages`; request `ProductionStagesRequest`; response `ProductionStagesDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{orderId}/stages/{id}` — `updateProductionStages`; request `ProductionStagesUpdateRequest`; response `ProductionStagesDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/losses` — `addProductionLosses`; request `ProductionLossesRequest`; response `ProductionLossesDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{id}/post` — `postProductionStage`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `mfg.post`.
- `GET /api/v1/production-orders/{id}/reconciliation` — `getProductionReconciliation`; request `none`; response `Reconciliation`; success 200; permission `mfg.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/ReconcileStage/ReconcileStageCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/ReconcileStage/ReconcileStageHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/ReconcileStage/ReconcileStageValidator.cs`

Acceptance: An apparently balanced overall total cannot conceal an unbalanced oven or sorting stage.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-11`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## F2-12 Recorded peeling and reprocessing costs

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S5**. Use case: `UC-F2-12`. Acceptance: `AT-F2-12`.

Requirement: Capture approved raw, oven, energy, labor, equipment, additional and reprocessing costs without activating an unapproved allocation policy.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `mfg.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `production_costs`, `production_orders`

Contract operations:

- `GET /api/v1/production-orders` — `listProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `GET /api/v1/production-orders/{id}` — `getProductionOrders`; request `none`; response `ProductionOrdersDto`; success 200; permission `mfg.view`.
- `POST /api/v1/production-orders` — `createProductionOrders`; request `ProductionOrdersRequest`; response `ProductionOrdersDto`; success 201; permission `mfg.create`.
- `PUT /api/v1/production-orders/{id}` — `updateProductionOrders`; request `ProductionOrdersUpdateRequest`; response `ProductionOrdersDto`; success 200; permission `mfg.create`.
- `POST /api/v1/production-orders/{orderId}/stages/{stageId}/costs` — `addProductionCosts`; request `ProductionCostsRequest`; response `ProductionCostsDto`; success 200; permission `mfg.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordPeelingCosts/RecordPeelingCostsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordPeelingCosts/RecordPeelingCostsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Manufacturing/RecordPeelingCosts/RecordPeelingCostsValidator.cs`

Acceptance: Recovered material is not charged twice, and output cost-allocation rules remain disabled until approved.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-F2-12`.

Source: C p. 9; B p. 8-10,13. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## AGR-01 Agricultural warehouse operations

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-01`. Acceptance: `AT-AGR-01`.

Requirement: Use the same Al Oweinat inventory for agricultural seeds, fertilizers, purchases, balances, receipts and stage issues, including documented agricultural sorting outputs where approved.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.store`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`, `lots`, `stock_balances`

Contract operations:

- `GET /api/v1/stock/balances` — `getStockBalances`; request `none`; response `StockBalancesDto`; success 200; permission `stock.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/GetAgriculturalStock/GetAgriculturalStockQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/GetAgriculturalStock/GetAgriculturalStockHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/GetAgriculturalStock/GetAgriculturalStockValidator.cs`

Acceptance: Agriculture and Inventory report and reduce the same stock balance rather than maintaining competing balances.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-01`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-02 Agricultural seasons

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-02`. Acceptance: `AT-AGR-02`.

Requirement: Create seasons with valid dates and associate work units and harvest with their actual season. Financial closure requires its own approved workflow.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_seasons`

Contract operations:

- `GET /api/v1/agri/seasons` — `listAgriSeasons`; request `none`; response `AgriSeasonsDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/seasons/{id}` — `getAgriSeasons`; request `none`; response `AgriSeasonsDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/seasons` — `createAgriSeasons`; request `AgriSeasonsRequest`; response `AgriSeasonsDto`; success 201; permission `agri.manage`.
- `PUT /api/v1/agri/seasons/{id}` — `updateAgriSeasons`; request `AgriSeasonsUpdateRequest`; response `AgriSeasonsDto`; success 200; permission `agri.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageSeasons/ManageSeasonsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageSeasons/ManageSeasonsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageSeasons/ManageSeasonsValidator.cs`

Acceptance: Every work unit and harvest receipt belongs to the correct season without mixing season data.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-02`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-03 Work units called Bayft

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-03`. Acceptance: `AT-AGR-03`.

Requirement: Create each work unit within a season. The business meaning and naming of Bayft must be confirmed before finalizing its operational model.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_work_units`

Contract operations:

- `GET /api/v1/agri/work-units` — `listAgriWorkUnits`; request `none`; response `AgriWorkUnitsDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/work-units/{id}` — `getAgriWorkUnits`; request `none`; response `AgriWorkUnitsDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/work-units` — `createAgriWorkUnits`; request `AgriWorkUnitsRequest`; response `AgriWorkUnitsDto`; success 201; permission `agri.manage`.
- `PUT /api/v1/agri/work-units/{id}` — `updateAgriWorkUnits`; request `AgriWorkUnitsUpdateRequest`; response `AgriWorkUnitsDto`; success 200; permission `agri.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageWorkUnits/ManageWorkUnitsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageWorkUnits/ManageWorkUnitsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageWorkUnits/ManageWorkUnitsValidator.cs`

Acceptance: One approved work unit can contain multiple distinct stages according to the agreed model.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-03`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-04 Flexible work-unit stages

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-04`. Acceptance: `AT-AGR-04`.

Requirement: Record stage name, sequence, dates, responsible operator, inputs, labor, equipment, expenses, status and notes without a hardcoded stage count.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_stages`

Contract operations:

- `GET /api/v1/agri/work-units/{workUnitId}/stages` — `listAgriStages`; request `none`; response `AgriStagesDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/work-units/{workUnitId}/stages/{id}` — `getAgriStages`; request `none`; response `AgriStagesDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/work-units/{workUnitId}/stages` — `createAgriStages`; request `AgriStagesRequest`; response `AgriStagesDto`; success 201; permission `agri.manage`.
- `PUT /api/v1/agri/work-units/{workUnitId}/stages/{id}` — `updateAgriStages`; request `AgriStagesUpdateRequest`; response `AgriStagesDto`; success 200; permission `agri.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageAgriculturalStages/ManageAgriculturalStagesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageAgriculturalStages/ManageAgriculturalStagesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageAgriculturalStages/ManageAgriculturalStagesValidator.cs`

Acceptance: Adding a sixth stage does not require a code change or the creation of an artificial replacement work unit.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-04`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-05 Stage inputs

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-05`. Acceptance: `AT-AGR-05`.

Requirement: Link consumed seeds and fertilizer to the agricultural stage through traceable stock issue documents and approved units.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_stage_inputs`, `stock_document_lines`, `stock_documents`

Contract operations:

- `POST /api/v1/agri/stages/{id}/inputs` — `issueAgriculturalInput`; request `AgriInputRequest`; response `StockDocumentView`; success 200; permission `agri.manage AND stock.create`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/IssueStageInputs/IssueStageInputsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/IssueStageInputs/IssueStageInputsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/IssueStageInputs/IssueStageInputsValidator.cs`

Acceptance: A stage input creates one traceable stock issue and is not charged again through a second agricultural record.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-05`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-06 Equipment register

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-06`. Acceptance: `AT-AGR-06`.

Requirement: Maintain the approved equipment register with identity, status and information needed for agricultural usage tracking.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.equipment`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `equipment`

Contract operations:

- `GET /api/v1/agri/equipment` — `listEquipment`; request `none`; response `EquipmentDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/equipment/{id}` — `getEquipment`; request `none`; response `EquipmentDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/equipment` — `createEquipment`; request `EquipmentRequest`; response `EquipmentDto`; success 201; permission `agri.equipment`.
- `PUT /api/v1/agri/equipment/{id}` — `updateEquipment`; request `EquipmentUpdateRequest`; response `EquipmentDto`; success 200; permission `agri.equipment`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageEquipment/ManageEquipmentCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageEquipment/ManageEquipmentHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageEquipment/ManageEquipmentValidator.cs`

Acceptance: An authorized user selects a valid active equipment item, and historical usage remains identifiable after deactivation.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-06`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-07 Equipment usage

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-07`. Acceptance: `AT-AGR-07`.

Requirement: Record actual equipment usage, hours, cost and agricultural stage references without duplicating the underlying expense.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.equipment`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `equipment_usage`

Contract operations:

- `GET /api/v1/agri/equipment-usage` — `listEquipmentUsage`; request `none`; response `EquipmentUsageDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/equipment-usage/{id}` — `getEquipmentUsage`; request `none`; response `EquipmentUsageDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/equipment-usage` — `createEquipmentUsage`; request `EquipmentUsageRequest`; response `EquipmentUsageDto`; success 201; permission `agri.equipment`.
- `PUT /api/v1/agri/equipment-usage/{id}` — `updateEquipmentUsage`; request `EquipmentUsageUpdateRequest`; response `EquipmentUsageDto`; success 200; permission `agri.equipment`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/RecordEquipmentUsage/RecordEquipmentUsageCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/RecordEquipmentUsage/RecordEquipmentUsageHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/RecordEquipmentUsage/RecordEquipmentUsageValidator.cs`

Acceptance: The same usage contributes once to stage costs and retains its equipment and source-expense references.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-07`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-08 Agricultural cash account

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-08`. Acceptance: `AT-AGR-08`.

Requirement: Use the agricultural cash account as part of the unified finance source, with the relevant cash permissions and agricultural scope.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.cash`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `cash_bank_accounts`, `financial_documents`

Contract operations:

- `GET /api/v1/agri/cash-entries` — `getAgriculturalCash`; request `none`; response `FinancialDocumentsDto`; success 200; permission `agri.cash AND finance.cash`.
- `GET /api/v1/cash-bank-accounts` — `listCashBankAccounts`; request `none`; response `CashBankAccountsDto`; success 200; permission `finance.view`.
- `GET /api/v1/cash-bank-accounts/{id}` — `getCashBankAccounts`; request `none`; response `CashBankAccountsDto`; success 200; permission `finance.view`.
- `POST /api/v1/cash-bank-accounts` — `createCashBankAccounts`; request `CashBankAccountsRequest`; response `CashBankAccountsDto`; success 201; permission `finance.manage`.
- `PUT /api/v1/cash-bank-accounts/{id}` — `updateCashBankAccounts`; request `CashBankAccountsUpdateRequest`; response `CashBankAccountsDto`; success 200; permission `finance.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageAgriculturalCash/ManageAgriculturalCashCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageAgriculturalCash/ManageAgriculturalCashHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageAgriculturalCash/ManageAgriculturalCashValidator.cs`

Acceptance: A receipt or payment appears once in the shared cash history and is not deducted again by the agricultural module.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-08`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## AGR-09 Transport vehicles and trips

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-09`. Acceptance: `AT-AGR-09`.

Requirement: Maintain vehicles and record trips, dates, loads, costs and applicable stage/document/expense references.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.transport`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `transport_trips`, `transport_vehicles`

Contract operations:

- `GET /api/v1/transport/vehicles` — `listTransportVehicles`; request `none`; response `TransportVehiclesDto`; success 200; permission `agri.view`.
- `GET /api/v1/transport/vehicles/{id}` — `getTransportVehicles`; request `none`; response `TransportVehiclesDto`; success 200; permission `agri.view`.
- `POST /api/v1/transport/vehicles` — `createTransportVehicles`; request `TransportVehiclesRequest`; response `TransportVehiclesDto`; success 201; permission `agri.transport`.
- `PUT /api/v1/transport/vehicles/{id}` — `updateTransportVehicles`; request `TransportVehiclesUpdateRequest`; response `TransportVehiclesDto`; success 200; permission `agri.transport`.
- `GET /api/v1/transport/trips` — `listTransportTrips`; request `none`; response `TransportTripsDto`; success 200; permission `agri.view`.
- `GET /api/v1/transport/trips/{id}` — `getTransportTrips`; request `none`; response `TransportTripsDto`; success 200; permission `agri.view`.
- `POST /api/v1/transport/trips` — `createTransportTrips`; request `TransportTripsRequest`; response `TransportTripsDto`; success 201; permission `agri.transport`.
- `PUT /api/v1/transport/trips/{id}` — `updateTransportTrips`; request `TransportTripsUpdateRequest`; response `TransportTripsDto`; success 200; permission `agri.transport`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageTransport/ManageTransportCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageTransport/ManageTransportHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ManageTransport/ManageTransportValidator.cs`

Acceptance: A trip remains linked to its source activity and its cost is not counted twice in finance and agricultural totals.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-09`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-10 Harvest receiving

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-10`. Acceptance: `AT-AGR-10`.

Requirement: Record harvested item, lot, quantity, work-unit stage, season and receiving warehouse through a single linked receipt workflow.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.harvest`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `harvest_receipts`, `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/agri/harvest-receipts` — `listHarvestReceipts`; request `none`; response `HarvestReceiptsDto`; success 200; permission `agri.view`.
- `GET /api/v1/agri/harvest-receipts/{id}` — `getHarvestReceipts`; request `none`; response `HarvestReceiptsDto`; success 200; permission `agri.view`.
- `POST /api/v1/agri/harvest-receipts` — `createHarvestReceipts`; request `HarvestReceiptsRequest`; response `HarvestReceiptsDto`; success 201; permission `agri.harvest`.
- `PUT /api/v1/agri/harvest-receipts/{id}` — `updateHarvestReceipts`; request `HarvestReceiptsUpdateRequest`; response `HarvestReceiptsDto`; success 200; permission `agri.harvest`.
- `POST /api/v1/agri/harvest-receipts/{id}/submit` — `submitHarvestReceipt`; request `RevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.submit`.
- `POST /api/v1/agri/harvest-receipts/{id}/approve` — `approveHarvestReceipt`; request `RevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.approve`.
- `POST /api/v1/agri/harvest-receipts/{id}/reject` — `rejectHarvestReceipt`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.approve`.
- `POST /api/v1/agri/harvest-receipts/{id}/cancel` — `cancelHarvestReceipt`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.create`.
- `POST /api/v1/agri/harvest-receipts/{id}/post` — `postHarvestReceipt`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.post`.
- `POST /api/v1/agri/harvest-receipts/{id}/reverse` — `reverseHarvestReceipt`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `agri.harvest AND stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/ReceiveHarvest/ReceiveHarvestCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ReceiveHarvest/ReceiveHarvestHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/ReceiveHarvest/ReceiveHarvestValidator.cs`

Acceptance: Posting harvest increases the destination stock once and keeps the season and work-unit lineage intact.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-10`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## AGR-11 Recorded agricultural costs

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S6**. Use case: `UC-AGR-11`. Acceptance: `AT-AGR-11`.

Requirement: Aggregate approved recorded expenses and usage costs by season, work unit and stage. Per-feddan or per-ton allocation depends on accountant approval.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `agri.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `agri_expense_links`, `equipment_usage`, `expenses`, `transport_trips`

Contract operations:

- `GET /api/v1/agri/costs` — `getAgriculturalCosts`; request `none`; response `AgriculturalCostSummary`; success 200; permission `agri.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Agriculture/GetAgriculturalCosts/GetAgriculturalCostsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/GetAgriculturalCosts/GetAgriculturalCostsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Agriculture/GetAgriculturalCosts/GetAgriculturalCostsValidator.cs`

Acceptance: Show recorded totals separately and do not present a final allocated unit cost before its basis has been approved.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-AGR-11`.

Source: C p. 10; B p. 10,13,16-17. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## FIN-01 Cash and bank accounts

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-01`. Acceptance: `AT-FIN-01`.

Requirement: Maintain approved cash/bank accounts and their receipt, payment and transfer documents using one finance source.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.cash`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `cash_bank_accounts`, `document_reversals`, `documents`, `expenses`, `financial_documents`, `journal_entries`, `journal_lines`

Contract operations:

- `GET /api/v1/cash-bank-accounts` — `listCashBankAccounts`; request `none`; response `CashBankAccountsDto`; success 200; permission `finance.view`.
- `GET /api/v1/cash-bank-accounts/{id}` — `getCashBankAccounts`; request `none`; response `CashBankAccountsDto`; success 200; permission `finance.view`.
- `POST /api/v1/cash-bank-accounts` — `createCashBankAccounts`; request `CashBankAccountsRequest`; response `CashBankAccountsDto`; success 201; permission `finance.manage`.
- `PUT /api/v1/cash-bank-accounts/{id}` — `updateCashBankAccounts`; request `CashBankAccountsUpdateRequest`; response `CashBankAccountsDto`; success 200; permission `finance.manage`.
- `GET /api/v1/financial-documents` — `listFinancialDocuments`; request `none`; response `FinancialDocumentsDto`; success 200; permission `finance.view`.
- `GET /api/v1/financial-documents/{id}` — `getFinancialDocuments`; request `none`; response `FinancialDocumentsDto`; success 200; permission `finance.view`.
- `POST /api/v1/financial-documents` — `createFinancialDocuments`; request `FinancialDocumentsRequest`; response `FinancialDocumentsDto`; success 201; permission `finance.cash`.
- `PUT /api/v1/financial-documents/{id}` — `updateFinancialDocuments`; request `FinancialDocumentsUpdateRequest`; response `FinancialDocumentsDto`; success 200; permission `finance.cash`.
- `POST /api/v1/financial-documents/{id}/submit` — `submitFinancialDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.cash`.
- `POST /api/v1/financial-documents/{id}/approve` — `approveFinancialDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.cash`.
- `POST /api/v1/financial-documents/{id}/reject` — `rejectFinancialDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.cash`.
- `POST /api/v1/financial-documents/{id}/cancel` — `cancelFinancialDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.cash`.
- `POST /api/v1/financial-documents/{id}/post` — `postFinancialDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.cash`.
- `POST /api/v1/financial-documents/{id}/reverse` — `reverseFinancialDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/ManageCashBankAccounts/ManageCashBankAccountsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ManageCashBankAccounts/ManageCashBankAccountsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ManageCashBankAccounts/ManageCashBankAccountsValidator.cs`

Acceptance: A cash transfer is traceable on both sides and does not create a duplicate cash effect through another module.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-01`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## FIN-02 Party financial statements

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-02`. Acceptance: `AT-FIN-02`.

Requirement: Show authorized customer and supplier activity, open items, settlements and balances from the unified party and finance records.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `financial_documents`, `receivable_payable_items`, `settlement_allocations`

Contract operations:

- `GET /api/v1/parties/{id}/statement` — `getPartyStatement`; request `none`; response `ReceivablePayableItemsDto`; success 200; permission `finance.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/GetPartyStatements/GetPartyStatementsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/GetPartyStatements/GetPartyStatementsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/GetPartyStatements/GetPartyStatementsValidator.cs`

Acceptance: A party's statement reconciles with its source documents, and users lacking finance permission cannot see financial balances.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-02`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## FIN-03 Expenses and payables

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-03`. Acceptance: `AT-FIN-03`.

Requirement: Record approved expenses and outstanding obligations with valid cost centers, parties, payment links and the required approval policy.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.expense`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `document_reversals`, `documents`, `expenses`, `financial_documents`, `journal_entries`, `journal_lines`

Contract operations:

- `GET /api/v1/expenses` — `listExpenses`; request `none`; response `ExpensesDto`; success 200; permission `finance.view`.
- `GET /api/v1/expenses/{id}` — `getExpenses`; request `none`; response `ExpensesDto`; success 200; permission `finance.view`.
- `POST /api/v1/expenses` — `createExpenses`; request `ExpensesRequest`; response `ExpensesDto`; success 201; permission `finance.expense`.
- `PUT /api/v1/expenses/{id}` — `updateExpenses`; request `ExpensesUpdateRequest`; response `ExpensesDto`; success 200; permission `finance.expense`.
- `POST /api/v1/expenses/{id}/submit` — `submitExpenses`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.expense`.
- `POST /api/v1/expenses/{id}/approve` — `approveExpenses`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.expense`.
- `POST /api/v1/expenses/{id}/reject` — `rejectExpenses`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.expense`.
- `POST /api/v1/expenses/{id}/cancel` — `cancelExpenses`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.expense`.
- `POST /api/v1/expenses/{id}/post` — `postExpenses`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.expense`.
- `POST /api/v1/expenses/{id}/reverse` — `reverseExpenses`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/ManageExpenses/ManageExpensesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ManageExpenses/ManageExpensesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ManageExpenses/ManageExpensesValidator.cs`

Acceptance: Recorded expense, paid and outstanding amounts remain traceable without duplicate cash deductions; unapproved approval limits are not invented.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-03`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## FIN-04 Activity cost summaries

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-04`. Acceptance: `AT-FIN-04`.

Requirement: Group recorded costs by approved cost centers and operational activity without assuming an unapproved allocation method.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `cost_centers`, `expenses`

Contract operations:

- `GET /api/v1/cost-centers` — `listCostCenters`; request `none`; response `CostCentersDto`; success 200; permission `finance.view`.
- `GET /api/v1/cost-centers/{id}` — `getCostCenters`; request `none`; response `CostCentersDto`; success 200; permission `finance.view`.
- `POST /api/v1/cost-centers` — `createCostCenters`; request `CostCentersRequest`; response `CostCentersDto`; success 201; permission `finance.manage`.
- `PUT /api/v1/cost-centers/{id}` — `updateCostCenters`; request `CostCentersUpdateRequest`; response `CostCentersDto`; success 200; permission `finance.manage`.
- `GET /api/v1/expenses` — `listExpenses`; request `none`; response `ExpensesDto`; success 200; permission `finance.view`.
- `GET /api/v1/expenses/{id}` — `getExpenses`; request `none`; response `ExpensesDto`; success 200; permission `finance.view`.
- `POST /api/v1/expenses` — `createExpenses`; request `ExpensesRequest`; response `ExpensesDto`; success 201; permission `finance.expense`.
- `PUT /api/v1/expenses/{id}` — `updateExpenses`; request `ExpensesUpdateRequest`; response `ExpensesDto`; success 200; permission `finance.expense`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/GetActivityCosts/GetActivityCostsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/GetActivityCosts/GetActivityCostsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/GetActivityCosts/GetActivityCostsValidator.cs`

Acceptance: The activity total reconciles to the underlying approved records and does not count a linked expense twice.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-04`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## FIN-05 Chart of accounts

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-05`. Acceptance: `AT-FIN-05`.

Requirement: Maintain the accountant-approved account hierarchy, account types and postable-account flags. The final chart requires approval.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `accounts`

Contract operations:

- `GET /api/v1/accounts` — `listAccounts`; request `none`; response `AccountsDto`; success 200; permission `finance.view`.
- `GET /api/v1/accounts/{id}` — `getAccounts`; request `none`; response `AccountsDto`; success 200; permission `finance.view`.
- `POST /api/v1/accounts` — `createAccounts`; request `AccountsRequest`; response `AccountsDto`; success 201; permission `finance.manage`.
- `PUT /api/v1/accounts/{id}` — `updateAccounts`; request `AccountsUpdateRequest`; response `AccountsDto`; success 200; permission `finance.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/ManageChartOfAccounts/ManageChartOfAccountsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ManageChartOfAccounts/ManageChartOfAccountsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ManageChartOfAccounts/ManageChartOfAccountsValidator.cs`

Acceptance: Reject invalid account hierarchy changes and prevent journal posting to a non-postable account or an unapproved placeholder chart.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-05`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## FIN-06 Manual journal entries

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-06`. Acceptance: `AT-FIN-06`.

Requirement: Create manual journal lines with debit/credit amounts, account and cost-center references, and enforce exact decimal balance before posting.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.post`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `document_reversals`, `documents`, `expenses`, `financial_documents`, `journal_entries`, `journal_lines`

Contract operations:

- `GET /api/v1/journal-entries` — `listJournalEntries`; request `none`; response `JournalEntriesDto`; success 200; permission `finance.view`.
- `GET /api/v1/journal-entries/{id}` — `getJournalEntries`; request `none`; response `JournalEntriesDto`; success 200; permission `finance.view`.
- `POST /api/v1/journal-entries` — `createJournalEntries`; request `JournalEntriesRequest`; response `JournalEntriesDto`; success 201; permission `finance.post`.
- `PUT /api/v1/journal-entries/{id}` — `updateJournalEntries`; request `JournalEntriesUpdateRequest`; response `JournalEntriesDto`; success 200; permission `finance.post`.
- `PUT /api/v1/journal-entries/{id}/lines` — `setJournalLines`; request `JournalLinesRequest`; response `JournalEntriesDto`; success 200; permission `finance.post AND draft_only`.
- `POST /api/v1/journal-entries/{id}/submit` — `submitJournalEntries`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.post`.
- `POST /api/v1/journal-entries/{id}/approve` — `approveJournalEntries`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.post`.
- `POST /api/v1/journal-entries/{id}/reject` — `rejectJournalEntries`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.post`.
- `POST /api/v1/journal-entries/{id}/cancel` — `cancelJournalEntries`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.post`.
- `POST /api/v1/journal-entries/{id}/post` — `postJournalEntries`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.post`.
- `POST /api/v1/journal-entries/{id}/reverse` — `reverseJournalEntries`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/PostJournal/PostJournalCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/PostJournal/PostJournalHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/PostJournal/PostJournalValidator.cs`

Acceptance: Reject an unbalanced journal; every line has exactly one positive side, and a valid balanced journal posts atomically.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-06`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## FIN-07 Journal reversal

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-07`. Acceptance: `AT-FIN-07`.

Requirement: Correct a posted journal with a new balanced reversing entry and an explicit link and reason; preserve the original.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.reverse`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `document_reversals`, `documents`, `expenses`, `financial_documents`, `journal_entries`, `journal_lines`

Contract operations:

- `POST /api/v1/journal-entries/{id}/reverse` — `reverseJournalEntries`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `finance.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/ReverseJournal/ReverseJournalCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ReverseJournal/ReverseJournalHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/ReverseJournal/ReverseJournalValidator.cs`

Acceptance: The original is unchanged, the reversal balances, and repeated reversal or direct modification is rejected.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-07`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## FIN-08 Open-item settlement

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-08`. Acceptance: `AT-FIN-08`.

Requirement: Allocate approved receipts/payments to open receivable/payable items under ordered locks, preserving the outstanding amount and allocation history.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `finance.post`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `financial_documents`, `receivable_payable_items`, `settlement_allocations`

Contract operations:

- `GET /api/v1/open-items` — `listOpenItems`; request `none`; response `ReceivablePayableItemsDto`; success 200; permission `finance.view`.
- `POST /api/v1/settlements` — `settleOpenItems`; request `SettlementRequest`; response `SettlementAllocationsDto`; success 200; permission `finance.post`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/SettleOpenItems/SettleOpenItemsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/SettleOpenItems/SettleOpenItemsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/SettleOpenItems/SettleOpenItemsValidator.cs`

Acceptance: Reject allocations above the payment or remaining debt, including concurrent attempts to settle the same outstanding amount twice.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-08`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## FIN-09 Hold automatic accounting

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S7**. Use case: `UC-FIN-09`. Acceptance: `AT-FIN-09`.

Requirement: Keep automatic postings from stock disabled until accounting, valuation, tax and currency rules have been approved and implemented.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `disabled_by_policy`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `policy_decisions`

Contract operations:

- `POST /api/v1/accounting/automatic-posting` — `runAutomaticAccounting`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.manage`.
- `GET /api/v1/policy-decisions` — `listPolicyDecisions`; request `none`; response `PolicyDecisionsDto`; success 200; permission `settings.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Finance/HoldAutomaticPosting/HoldAutomaticPostingCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/HoldAutomaticPosting/HoldAutomaticPostingHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Finance/HoldAutomaticPosting/HoldAutomaticPostingValidator.cs`

Acceptance: Posting a stock document generates no automatic journal while the strategy is disabled.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-FIN-09`.

Source: C p. 11; B p. 13,15-18,21. Source requirement state: `DISABLED_PENDING_DECISION`. Implementation state in this package: **PLANNED**.

## PS-01 Purchase documents

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S3**. Use case: `UC-PS-01`. Acceptance: `AT-PS-01`.

Requirement: Capture supplier, items, quantities, prices and receiving warehouse, preserving snapshots and one linked stock-receipt workflow.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `purchase.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `purchase_documents`, `purchase_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/purchase-documents` — `listPurchaseDocuments`; request `none`; response `PurchaseDocumentsDto`; success 200; permission `stock.view`.
- `GET /api/v1/purchase-documents/{id}` — `getPurchaseDocuments`; request `none`; response `PurchaseDocumentsDto`; success 200; permission `stock.view`.
- `POST /api/v1/purchase-documents` — `createPurchaseDocuments`; request `PurchaseDocumentsRequest`; response `PurchaseDocumentsDto`; success 201; permission `purchase.create`.
- `PUT /api/v1/purchase-documents/{id}` — `updatePurchaseDocuments`; request `PurchaseDocumentsUpdateRequest`; response `PurchaseDocumentsDto`; success 200; permission `purchase.create`.
- `PUT /api/v1/purchase-documents/{id}/lines` — `setPurchaseLines`; request `PurchaseLinesSetRequest`; response `PurchaseDocumentsDto`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/submit` — `submitPurchaseDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/approve` — `approvePurchaseDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/purchase-documents/{id}/reject` — `rejectPurchaseDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/purchase-documents/{id}/cancel` — `cancelPurchaseDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/post` — `postPurchaseDocuments`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/purchase-documents/{id}/reverse` — `reversePurchaseDocuments`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Trading/CreatePurchase/CreatePurchaseCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/CreatePurchase/CreatePurchaseHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/CreatePurchase/CreatePurchaseValidator.cs`

Acceptance: Creating a receipt reference does not change stock before the canonical posting transition, and a retry cannot create another receipt.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-PS-01`.

Source: C p. 12; B p. 14,17,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## PS-02 Sales documents

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S3**. Use case: `UC-PS-02`. Acceptance: `AT-PS-02`.

Requirement: Capture customer, items, quantities, prices, source warehouse and lots, and coordinate one linked stock issue with availability checks.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `sales.create`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `sales_documents`, `sales_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/sales-documents` — `listSalesDocuments`; request `none`; response `SalesDocumentsDto`; success 200; permission `stock.view`.
- `GET /api/v1/sales-documents/{id}` — `getSalesDocuments`; request `none`; response `SalesDocumentsDto`; success 200; permission `stock.view`.
- `POST /api/v1/sales-documents` — `createSalesDocuments`; request `SalesDocumentsRequest`; response `SalesDocumentsDto`; success 201; permission `sales.create`.
- `PUT /api/v1/sales-documents/{id}` — `updateSalesDocuments`; request `SalesDocumentsUpdateRequest`; response `SalesDocumentsDto`; success 200; permission `sales.create`.
- `PUT /api/v1/sales-documents/{id}/lines` — `setSalesLines`; request `SalesLinesSetRequest`; response `SalesDocumentsDto`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/submit` — `submitSalesDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/approve` — `approveSalesDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/sales-documents/{id}/reject` — `rejectSalesDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/sales-documents/{id}/cancel` — `cancelSalesDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/post` — `postSalesDocuments`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/sales-documents/{id}/reverse` — `reverseSalesDocuments`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Trading/CreateSale/CreateSaleCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/CreateSale/CreateSaleHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/CreateSale/CreateSaleValidator.cs`

Acceptance: Repeated submission cannot produce a second stock issue for the same sale, and the issue source is explicit.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-PS-02`.

Source: C p. 12; B p. 14,17,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## PS-03 Historical party snapshots

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S3**. Use case: `UC-PS-03`. Acceptance: `AT-PS-03`.

Requirement: Preserve the party name, address and tax details used when the document was issued, independently of later master-data edits.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `cross_cutting_rule`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `purchase_documents`, `purchase_lines`, `sales_documents`, `sales_lines`, `stock_documents`

Contract operations:

- `GET /api/v1/purchase-documents` — `listPurchaseDocuments`; request `none`; response `PurchaseDocumentsDto`; success 200; permission `stock.view`.
- `GET /api/v1/purchase-documents/{id}` — `getPurchaseDocuments`; request `none`; response `PurchaseDocumentsDto`; success 200; permission `stock.view`.
- `POST /api/v1/purchase-documents` — `createPurchaseDocuments`; request `PurchaseDocumentsRequest`; response `PurchaseDocumentsDto`; success 201; permission `purchase.create`.
- `PUT /api/v1/purchase-documents/{id}` — `updatePurchaseDocuments`; request `PurchaseDocumentsUpdateRequest`; response `PurchaseDocumentsDto`; success 200; permission `purchase.create`.
- `PUT /api/v1/purchase-documents/{id}/lines` — `setPurchaseLines`; request `PurchaseLinesSetRequest`; response `PurchaseDocumentsDto`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/submit` — `submitPurchaseDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/approve` — `approvePurchaseDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/purchase-documents/{id}/reject` — `rejectPurchaseDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/purchase-documents/{id}/cancel` — `cancelPurchaseDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/post` — `postPurchaseDocuments`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/purchase-documents/{id}/reverse` — `reversePurchaseDocuments`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.
- `GET /api/v1/sales-documents` — `listSalesDocuments`; request `none`; response `SalesDocumentsDto`; success 200; permission `stock.view`.
- `GET /api/v1/sales-documents/{id}` — `getSalesDocuments`; request `none`; response `SalesDocumentsDto`; success 200; permission `stock.view`.
- `POST /api/v1/sales-documents` — `createSalesDocuments`; request `SalesDocumentsRequest`; response `SalesDocumentsDto`; success 201; permission `sales.create`.
- `PUT /api/v1/sales-documents/{id}` — `updateSalesDocuments`; request `SalesDocumentsUpdateRequest`; response `SalesDocumentsDto`; success 200; permission `sales.create`.
- `PUT /api/v1/sales-documents/{id}/lines` — `setSalesLines`; request `SalesLinesSetRequest`; response `SalesDocumentsDto`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/submit` — `submitSalesDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/approve` — `approveSalesDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/sales-documents/{id}/reject` — `rejectSalesDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/sales-documents/{id}/cancel` — `cancelSalesDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/post` — `postSalesDocuments`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/sales-documents/{id}/reverse` — `reverseSalesDocuments`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Trading/SnapshotParty/SnapshotPartyCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/SnapshotParty/SnapshotPartyHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/SnapshotParty/SnapshotPartyValidator.cs`

Acceptance: Changing a customer's address does not change the historical snapshot on an existing sales document.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-PS-03`.

Source: C p. 12; B p. 14,17,21. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## PS-04 Hold automatic receivable/payable integration

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S3**. Use case: `UC-PS-04`. Acceptance: `AT-PS-04`.

Requirement: Keep automatic linking of purchases and sales to financial open items disabled until the governing accounting rules are approved and tested.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `policy_pending`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `documents`, `policy_decisions`, `purchase_documents`, `purchase_lines`, `sales_documents`, `sales_lines`, `stock_documents`

Contract operations:

- `POST /api/v1/accounting/automatic-posting` — `runAutomaticAccounting`; request `RevisionCommand`; response `ActionResult`; success 200; permission `finance.manage`.
- `POST /api/v1/purchase-documents/{id}/submit` — `submitPurchaseDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/approve` — `approvePurchaseDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/purchase-documents/{id}/reject` — `rejectPurchaseDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/purchase-documents/{id}/cancel` — `cancelPurchaseDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `purchase.create`.
- `POST /api/v1/purchase-documents/{id}/post` — `postPurchaseDocuments`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/purchase-documents/{id}/reverse` — `reversePurchaseDocuments`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.
- `POST /api/v1/sales-documents/{id}/submit` — `submitSalesDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/approve` — `approveSalesDocuments`; request `RevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/sales-documents/{id}/reject` — `rejectSalesDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `stock.approve`.
- `POST /api/v1/sales-documents/{id}/cancel` — `cancelSalesDocuments`; request `ReasonedRevisionCommand`; response `ActionResult`; success 200; permission `sales.create`.
- `POST /api/v1/sales-documents/{id}/post` — `postSalesDocuments`; request `StockPostingCommand`; response `ActionResult`; success 200; permission `stock.post`.
- `POST /api/v1/sales-documents/{id}/reverse` — `reverseSalesDocuments`; request `ReasonedStockPostingCommand`; response `ActionResult`; success 200; permission `stock.reverse`.
- `GET /api/v1/policy-decisions` — `listPolicyDecisions`; request `none`; response `PolicyDecisionsDto`; success 200; permission `settings.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Trading/HoldAutomaticReceivables/HoldAutomaticReceivablesCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/HoldAutomaticReceivables/HoldAutomaticReceivablesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/HoldAutomaticReceivables/HoldAutomaticReceivablesValidator.cs`

Acceptance: The automatic financial generation remains disabled until its decision and implementation tests are complete.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-PS-04`.

Source: C p. 12; B p. 14,17,21. Source requirement state: `DISABLED_PENDING_DECISION`. Implementation state in this package: **PLANNED**.

## PS-05 Invoice template approval

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S3**. Use case: `UC-PS-05`. Acceptance: `AT-PS-05`.

Requirement: Treat the shown invoice layout as a reference until management and the accountant approve its final fields, layout and numbering.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `policy_pending`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `policy_decisions`, `settings`

Contract operations:

- `GET /api/v1/invoice-template` — `getInvoiceTemplate`; request `none`; response `InvoiceTemplateStatus`; success 200; permission `settings.manage`.
- `GET /api/v1/policy-decisions` — `listPolicyDecisions`; request `none`; response `PolicyDecisionsDto`; success 200; permission `settings.manage`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Trading/ConfigureInvoiceTemplate/ConfigureInvoiceTemplateCommand.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/ConfigureInvoiceTemplate/ConfigureInvoiceTemplateHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Trading/ConfigureInvoiceTemplate/ConfigureInvoiceTemplateValidator.cs`

Acceptance: The final invoice template and required fields are explicitly approved before it is treated as an official production layout.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-PS-05`.

Source: C p. 12; B p. 14,17,21. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## REP-01 Warehouse balance report

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-01`. Acceptance: `AT-REP-01`.

Requirement: Show quantity by item, warehouse and lot at an explicit reference time under the caller's scope.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`, `lots`, `stock_balances`

Contract operations:

- `GET /api/v1/reports/warehouse-balances` — `getReportWarehouseBalances`; request `none`; response `ReportWarehouseBalancesRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/WarehouseBalances/WarehouseBalancesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/WarehouseBalances/WarehouseBalancesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/WarehouseBalances/WarehouseBalancesValidator.cs`

Acceptance: The report equals the ledger aggregate for the same scope, units and point in time.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-01`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-02 Item movement report

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-02`. Acceptance: `AT-REP-02`.

Requirement: Show opening quantity, signed movements, document references and running/closing balances in stable order.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `items`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/reports/item-movement` — `getReportItemMovement`; request `none`; response `ReportItemMovementRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ItemMovement/ItemMovementQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ItemMovement/ItemMovementHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ItemMovement/ItemMovementValidator.cs`

Acceptance: Opening plus movements equals closing quantity, including across pagination and selected-period boundaries.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-02`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-03 Receipts and issues report

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S8**. Use case: `UC-REP-03`. Acceptance: `AT-REP-03`.

Requirement: Summarize receipts and issues by document type and source reference with correct reversal signs.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `stock_ledger_entries`

Contract operations:

- `GET /api/v1/reports/receipts-issues` — `getReportReceiptsIssues`; request `none`; response `ReportReceiptsIssuesRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ReceiptsIssues/ReceiptsIssuesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ReceiptsIssues/ReceiptsIssuesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ReceiptsIssues/ReceiptsIssuesValidator.cs`

Acceptance: A reversal is not reported as a new purchase or new production event.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-03`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-04 Warehouse transfer report

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-04`. Acceptance: `AT-REP-04`.

Requirement: Show source and destination warehouses, items, lots and quantities for each transfer.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `stock_documents`, `stock_ledger_entries`

Contract operations:

- `GET /api/v1/reports/stock-transfers` — `getReportStockTransfers`; request `none`; response `ReportStockTransfersRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/StockTransfers/StockTransfersQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/StockTransfers/StockTransfersHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/StockTransfers/StockTransfersValidator.cs`

Acceptance: Each posted transfer has equal and opposite sides from the same atomic transaction.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-04`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-05 Stock-count differences report

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-05`. Acceptance: `AT-REP-05`.

Requirement: Show snapshot quantity, actual count, difference, cutoff and the linked adjustment document.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `stock_count_lines`, `stock_counts`

Contract operations:

- `GET /api/v1/reports/stock-counts` — `getReportStockCounts`; request `none`; response `ReportStockCountsRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/StockCounts/StockCountsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/StockCounts/StockCountsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/StockCounts/StockCountsValidator.cs`

Acceptance: Every applied difference is linked to its approved adjustment workflow and the count reference time is visible.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-05`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-06 Factory 1 production report

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S8**. Use case: `UC-REP-06`. Acceptance: `AT-REP-06`.

Requirement: Report sorting inputs, actual output grades, by-products, losses and relevant references.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_outputs`

Contract operations:

- `GET /api/v1/reports/sorting-production` — `getReportSortingProduction`; request `none`; response `ReportSortingProductionRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/SortingProduction/SortingProductionQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/SortingProduction/SortingProductionHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/SortingProduction/SortingProductionValidator.cs`

Acceptance: Final production is distinguished from intermediate and recycled material.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-06`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-07 Factory 2 production report

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-07`. Acceptance: `AT-REP-07`.

Requirement: Show oven, peeling, sorting and reprocessing flows with their stage and source links.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_orders`, `production_stages`

Contract operations:

- `GET /api/v1/reports/peeling-production` — `getReportPeelingProduction`; request `none`; response `ReportPeelingProductionRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/PeelingProduction/PeelingProductionQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/PeelingProduction/PeelingProductionHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/PeelingProduction/PeelingProductionValidator.cs`

Acceptance: Recovered material is not counted again as additional final output when it is consumed by a later stage.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-07`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-08 Production loss report

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-08`. Acceptance: `AT-REP-08`.

Requirement: Report stage/order losses with a stated percentage denominator and separate treatment of impurities and intermediate material.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_losses`, `production_stages`

Contract operations:

- `GET /api/v1/reports/production-loss` — `getReportProductionLoss`; request `none`; response `ReportProductionLossRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ProductionLoss/ProductionLossQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ProductionLoss/ProductionLossHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ProductionLoss/ProductionLossValidator.cs`

Acceptance: A 250 KG oven loss from 5000 KG input is shown as 5 percent for that stage.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-08`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-09 Nesba and recovered-product report

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S8**. Use case: `UC-REP-09`. Acceptance: `AT-REP-09`.

Requirement: Show intermediate quantity, selected path, stock movements, recovered allocations and remaining quantity.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_outputs`, `reprocessing_links`

Contract operations:

- `GET /api/v1/reports/nesba-recovered` — `getReportNesbaRecovered`; request `none`; response `ReportNesbaRecoveredRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/NesbaRecovered/NesbaRecoveredQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/NesbaRecovered/NesbaRecoveredHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/NesbaRecovered/NesbaRecoveredValidator.cs`

Acceptance: The reader can identify remaining intermediate stock without adding it to already counted final output.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-09`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-10 Recorded production cost report

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-10`. Acceptance: `AT-REP-10`.

Requirement: Show recorded labor, energy, equipment and additional costs independently from unapproved allocated unit costs.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `production_costs`

Contract operations:

- `GET /api/v1/reports/production-costs` — `getReportProductionCosts`; request `none`; response `ReportProductionCostsRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ProductionCosts/ProductionCostsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ProductionCosts/ProductionCostsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ProductionCosts/ProductionCostsValidator.cs`

Acceptance: Recorded costs remain visible even while output allocation or final unit cost is pending approval.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-10`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-11 Agricultural cost report

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-11`. Acceptance: `AT-REP-11`.

Requirement: Report season, stage and cost-center expenses and recorded operating costs.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_expense_links`, `expenses`

Contract operations:

- `GET /api/v1/reports/agricultural-costs` — `getReportAgriculturalCosts`; request `none`; response `ReportAgriculturalCostsRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/AgriculturalCosts/AgriculturalCostsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/AgriculturalCosts/AgriculturalCostsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/AgriculturalCosts/AgriculturalCostsValidator.cs`

Acceptance: Do not present a final per-feddan or per-ton cost before its allocation basis is approved.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-11`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-12 Work-unit report

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S8**. Use case: `UC-REP-12`. Acceptance: `AT-REP-12`.

Requirement: Show the approved work-unit identity, status, stages, inputs and recorded costs.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `agri_stages`, `agri_work_units`

Contract operations:

- `GET /api/v1/reports/work-units` — `getReportWorkUnits`; request `none`; response `ReportWorkUnitsRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/WorkUnits/WorkUnitsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/WorkUnits/WorkUnitsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/WorkUnits/WorkUnitsValidator.cs`

Acceptance: The report follows the agreed Bayft definition and reconciles with its constituent stages.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-12`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-13 Equipment usage report

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-13`. Acceptance: `AT-REP-13`.

Requirement: Report equipment use, dates, hours, costs and agricultural source references.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `equipment_usage`

Contract operations:

- `GET /api/v1/reports/equipment-usage` — `getReportEquipmentUsage`; request `none`; response `ReportEquipmentUsageRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/EquipmentUsage/EquipmentUsageQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/EquipmentUsage/EquipmentUsageHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/EquipmentUsage/EquipmentUsageValidator.cs`

Acceptance: The same equipment usage is not counted through both its usage record and the linked expense.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-13`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-14 Transport trip report

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-14`. Acceptance: `AT-REP-14`.

Requirement: Report trips, loads, costs and linked operating documents under the selected period and units.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `transport_trips`

Contract operations:

- `GET /api/v1/reports/transport-trips` — `getReportTransportTrips`; request `none`; response `ReportTransportTripsRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/TransportTrips/TransportTripsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/TransportTrips/TransportTripsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/TransportTrips/TransportTripsValidator.cs`

Acceptance: Reported totals reconcile to the same underlying trip records and filters.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-14`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-15 Customer and supplier activity report

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S8**. Use case: `UC-REP-15`. Acceptance: `AT-REP-15`.

Requirement: Show party activity and eligible documents/balances only under the required permissions.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `parties`, `receivable_payable_items`

Contract operations:

- `GET /api/v1/reports/party-activity` — `getReportPartyActivity`; request `none`; response `ReportPartyActivityRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/PartyActivity/PartyActivityQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/PartyActivity/PartyActivityHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/PartyActivity/PartyActivityValidator.cs`

Acceptance: Financial balances are not disclosed to users who lack finance access.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-15`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-16 Purchase and sales report

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-16`. Acceptance: `AT-REP-16`.

Requirement: Report purchase/sales documents, quantities, recorded values and effective states.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `purchase_documents`, `sales_documents`

Contract operations:

- `GET /api/v1/reports/purchase-sales` — `getReportPurchaseSales`; request `none`; response `ReportPurchaseSalesRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/PurchaseSales/PurchaseSalesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/PurchaseSales/PurchaseSalesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/PurchaseSales/PurchaseSalesValidator.cs`

Acceptance: Draft or cancelled documents are not silently included in posted operational totals.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-16`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-17 Finance and expense report

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-17`. Acceptance: `AT-REP-17`.

Requirement: Expose authorized journals, expenses, payables and cash information using both reporting and finance permissions.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view + finance.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `expenses`, `financial_documents`

Contract operations:

- `GET /api/v1/reports/finance-expenses` — `getReportFinanceExpenses`; request `none`; response `ReportFinanceExpensesRow`; success 200; permission `reports.view AND finance.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/FinanceExpenses/FinanceExpensesQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/FinanceExpenses/FinanceExpensesHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/FinanceExpenses/FinanceExpensesValidator.cs`

Acceptance: Require reports.view and finance.view for the screen and every export format.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-17`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-18 Executive operational reports

Owner: **Yara**. Reviewer: **Emad**. Sprint: **S8**. Use case: `UC-REP-18`. Acceptance: `AT-REP-18`.

Requirement: Provide management summaries constrained by each main user's actual permissions and resource scope.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `production_orders`

Contract operations:

- `GET /api/v1/reports/executive-reports` — `getReportExecutiveReports`; request `none`; response `ReportExecutiveReportsRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ExecutiveReports/ExecutiveReportsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ExecutiveReports/ExecutiveReportsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ExecutiveReports/ExecutiveReportsValidator.cs`

Acceptance: Financial indicators cannot bypass the access rules protecting their source data.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-18`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-19 Dashboard KPIs

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-REP-19`. Acceptance: `AT-REP-19`.

Requirement: Compute approved database-backed indicators using the same date, warehouse, factory and item context as drill-down reports.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `financial_documents`, `production_orders`, `stock_balances`

Contract operations:

- `GET /api/v1/reports/dashboard-kpis` — `getReportDashboardKpis`; request `none`; response `ReportDashboardKpisRow`; success 200; permission `reports.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/DashboardKpis/DashboardKpisQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/DashboardKpis/DashboardKpisHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/DashboardKpis/DashboardKpisValidator.cs`

Acceptance: Identical filters, source data and reference time yield consistent dashboard and detail totals.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-19`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## REP-20 Report printing and export

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-REP-20`. Acceptance: `AT-REP-20`.

Requirement: Provide permission-controlled printing, CSV and XLSX export using the report's existing filters and scope.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `reports.export`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`

Contract operations:

- `GET /api/v1/reports/{reportKey}/export` — `exportReport`; request `none`; response `binary`; success 200; permission `reports.export AND report_permission`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Reporting/ExportReports/ExportReportsQuery.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ExportReports/ExportReportsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/Reporting/ExportReports/ExportReportsValidator.cs`

Acceptance: Export does not broaden access or create/modify business records, and user text is protected against spreadsheet formula injection.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-REP-20`.

Source: C p. 13; B p. 14,17,20. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## SYS-01 Proposed approval notifications

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-SYS-01`. Acceptance: `AT-SYS-01`.

Requirement: Propose notifications to approvers when documents are submitted and to owners after approval/rejection. This feature requires management approval.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `authenticated`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `notifications`

Contract operations:

- `GET /api/v1/notifications` — `listNotifications`; request `none`; response `NotificationsDto`; success 200; permission `authenticated`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/System/ApprovalNotifications/ApprovalNotificationsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/System/ApprovalNotifications/ApprovalNotificationsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/System/ApprovalNotifications/ApprovalNotificationsValidator.cs`

Acceptance: No notification or document link is sent outside the recipient's scope; the feature is not treated as approved merely because it appears in a design.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-SYS-01`.

Source: C p. 14; B p. 14-18. Source requirement state: `PROPOSED_NOT_APPROVED`. Implementation state in this package: **PLANNED**.

## SYS-02 Proposed stock alerts

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-SYS-02`. Acceptance: `AT-SYS-02`.

Requirement: Propose low-stock or count-difference alerts with approved rules, recipients and repetition limits.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `stock.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: `notifications`

Contract operations:

- `GET /api/v1/notifications` — `listNotifications`; request `none`; response `NotificationsDto`; success 200; permission `authenticated`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/System/LowStockAlerts/LowStockAlertsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/System/LowStockAlerts/LowStockAlertsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/System/LowStockAlerts/LowStockAlertsValidator.cs`

Acceptance: An alert does not reserve or modify stock and respects the recipient's warehouse scope.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-SYS-02`.

Source: C p. 14; B p. 14-18. Source requirement state: `PROPOSED_NOT_APPROVED`. Implementation state in this package: **PLANNED**.

## SYS-03 Approved system settings

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-SYS-03`. Acceptance: `AT-SYS-03`.

Requirement: Record approved policy configuration, its decision owner and effective version. Pending policies do not become active through an arbitrary settings edit.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `settings.manage`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`, `policy_decisions`, `settings`

Contract operations:

- `GET /api/v1/settings` — `listSettings`; request `none`; response `SettingsDto`; success 200; permission `settings.manage`.
- `GET /api/v1/settings/{id}` — `getSettings`; request `none`; response `SettingsDto`; success 200; permission `settings.manage`.
- `POST /api/v1/settings` — `createSettings`; request `SettingsRequest`; response `SettingsDto`; success 201; permission `settings.manage`.
- `PUT /api/v1/settings/{id}` — `updateSettings`; request `SettingsUpdateRequest`; response `SettingsDto`; success 200; permission `settings.manage`.
- `GET /api/v1/policy-decisions` — `listPolicyDecisions`; request `none`; response `PolicyDecisionsDto`; success 200; permission `settings.manage`.
- `POST /api/v1/policy-decisions/{id}/approve` — `approvePolicyDecision`; request `PolicyApprovalRequest`; response `PolicyDecisionsDto`; success 200; permission `policy.approve AND policy_owner_scope`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/System/ManageSettings/ManageSettingsCommand.cs`
- `backend/src/FriendPeanut.Application/Features/System/ManageSettings/ManageSettingsHandler.cs`
- `backend/src/FriendPeanut.Application/Features/System/ManageSettings/ManageSettingsValidator.cs`

Acceptance: A settings change neither silently recalculates posted history nor activates an unapproved policy.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-SYS-03`.

Source: C p. 14; B p. 14-18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## SYS-04 Document numbering

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-SYS-04`. Acceptance: `AT-SYS-04`.

Requirement: Allocate a unique sequential document number by document type and year within the approved transaction boundary.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `system`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

- `backend/src/FriendPeanut.Infrastructure/Persistence/DocumentSequenceGenerator.cs`

Acceptance: Concurrent creation does not duplicate numbers; the numbering format, year handling and permitted gaps are documented.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-SYS-04`.

Source: C p. 14; B p. 14-18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## SYS-05 Protected audit history

Owner: **Mayar**. Reviewer: **Yara**. Sprint: **S8**. Use case: `UC-SYS-05`. Acceptance: `AT-SYS-05`.

Requirement: Record actor, time, action, entity, safe before/after data, reason and the required restricted security metadata in an append-only audit trail.

Work on this side: Implement the appropriate command/query, domain invariant or operational runbook at the listed path. Validate relationships, action permission and resource scope; coordinate one transaction for multi-record changes. Return the contracted DTO. Reuse existing operations instead of inventing a feature-specific endpoint.

Reference authorization: `audit.view`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `audit_events`

Contract operations:

- `GET /api/v1/audit-logs` — `listAuditEvents`; request `none`; response `AuditEventsDto`; success 200; permission `audit.view`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/System/ViewAuditLog/ViewAuditLogQuery.cs`
- `backend/src/FriendPeanut.Application/Features/System/ViewAuditLog/ViewAuditLogHandler.cs`
- `backend/src/FriendPeanut.Application/Features/System/ViewAuditLog/ViewAuditLogValidator.cs`

Acceptance: Every posting, reversal and permission change leaves an audit event without recording passwords, tokens or verification secrets.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-SYS-05`.

Source: C p. 14; B p. 14-18. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## OPS-01 On-premises deployment

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-OPS-01`. Acceptance: `AT-OPS-01`.

Requirement: Deploy PostgreSQL and the API on the internal Windows Server 2025 host; employee machines access the application over trusted HTTPS.

Work on this side: Prepare and verify the backend/operator runbook, scripts and evidence relevant to this feature. Coordinate infrastructure actions with Emad and the responsible operator. The design package itself performs no production deployment, disk formatting or import.

Reference authorization: `deployment_operator`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

- `GET /api/v1/health/live` — `getLiveness`; request `none`; response `HealthStatus`; success 200; permission `public`.
- `GET /api/v1/health/ready` — `getReadiness`; request `none`; response `HealthStatus`; success 200; permission `authenticated`.

Planned paths:

- `ops/windows/Install-Services.ps1`

Acceptance: An employee machine can access the API but cannot establish a direct PostgreSQL connection.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-OPS-01`.

Source: C p. 15; B p. 3-4,18,20-22. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## OPS-02 Private remote access

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-OPS-02`. Acceptance: `AT-OPS-02`.

Requirement: Allow external access only through the approved VPN, account/device binding, MFA and application permissions while the factory server and internet are available.

Work on this side: Prepare and verify the backend/operator runbook, scripts and evidence relevant to this feature. Coordinate infrastructure actions with Emad and the responsible operator. The design package itself performs no production deployment, disk formatting or import.

Reference authorization: `deployment_operator`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `app_users`, `auth_sessions`, `registered_devices`, `user_devices`

Contract operations:

- `GET /api/v1/devices` — `listDevices`; request `none`; response `RegisteredDevicesDto`; success 200; permission `users.manage`.
- `POST /api/v1/devices/{id}/approve` — `approveDevice`; request `DeviceApprovalCommand`; response `RegisteredDevicesDto`; success 200; permission `users.manage`.
- `POST /api/v1/devices/{id}/revoke` — `revokeDevice`; request `DeviceApprovalCommand`; response `RegisteredDevicesDto`; success 200; permission `users.manage`.
- `POST /api/v1/users/{id}/remote-access` — `setRemoteAccess`; request `RemoteAccessCommand`; response `PermissionProfile`; success 200; permission `users.manage`.

Planned paths:

- `ops/vpn/tailscale-policy.example.hujson`

Acceptance: An external unapproved device or account cannot reach the application; an authorized user succeeds through the approved VPN path.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-OPS-02`.

Source: C p. 15; B p. 3-4,18,20-22. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## OPS-03 Encrypted automatic backups

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-OPS-03`. Acceptance: `AT-OPS-03`.

Requirement: Use approved encrypted backups, a valid base backup plus continuous WAL for PITR, separate media and an off-server copy. Retention remains an explicit decision.

Work on this side: Prepare and verify the backend/operator runbook, scripts and evidence relevant to this feature. Coordinate infrastructure actions with Emad and the responsible operator. The design package itself performs no production deployment, disk formatting or import.

Reference authorization: `deployment_operator`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: POLICY_APPROVAL_REQUIRED: confirm the business decision and implement/test it before enabling the affected behavior. Independent read/capture work may continue.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

- `ops/backup/Backup-Database.ps1`

Acceptance: Produce a valid recoverable backup with evidence of its time, location, encryption and approved retention policy.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-OPS-03`.

Source: C p. 15; B p. 3-4,18,20-22. Source requirement state: `DECISION_PENDING`. Implementation state in this package: **PLANNED**.

## OPS-04 Tested restoration

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S8**. Use case: `UC-OPS-04`. Acceptance: `AT-OPS-04`.

Requirement: Document and periodically test restoration to a separate environment before go-live and after relevant operational changes.

Work on this side: Prepare and verify the backend/operator runbook, scripts and evidence relevant to this feature. Coordinate infrastructure actions with Emad and the responsible operator. The design package itself performs no production deployment, disk formatting or import.

Reference authorization: `deployment_operator`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

- `ops/backup/Restore-Database.ps1`

Acceptance: Restore the database and required supporting assets, then verify balances, document counts, permissions and application usability.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-OPS-04`.

Source: C p. 15; B p. 3-4,18,20-22. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## OPS-05 Legacy data migration

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S9**. Use case: `UC-OPS-05`. Acceptance: `AT-OPS-05`.

Requirement: Inspect and back up the old system, extract, clean and map items/warehouses/parties, stage and validate data, reconcile a dry run and obtain approval before final import.

Work on this side: Prepare and verify the backend/operator runbook, scripts and evidence relevant to this feature. Coordinate infrastructure actions with Emad and the responsible operator. The design package itself performs no production deployment, disk formatting or import.

Reference authorization: `deployment_operator`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: `documents`, `legacy_import_jobs`, `legacy_import_rows`

Contract operations:

- `POST /api/v1/legacy-imports` — `createLegacyImport`; request `LegacyImportRequest`; response `LegacyImportJobsDto`; success 201; permission `system.migrate`.
- `POST /api/v1/legacy-imports/{id}/validate` — `validateLegacyImport`; request `RevisionCommand`; response `LegacyImportJobsDto`; success 200; permission `system.migrate`.
- `POST /api/v1/legacy-imports/{id}/commit` — `commitLegacyImport`; request `RevisionCommand`; response `LegacyImportJobsDto`; success 200; permission `system.migrate`.

Planned paths:

- `backend/src/FriendPeanut.Application/Features/Operations/ImportLegacyData/ImportLegacyDataHandler.cs`

Acceptance: No production import occurs before successful rehearsal, reconciliation and rollback planning; retain the original source.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-OPS-05`.

Source: C p. 15; B p. 3-4,18,20-22. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.

## OPS-06 Protect existing disks

Owner: **Emad**. Reviewer: **Mayar**. Sprint: **S9**. Use case: `UC-OPS-06`. Acceptance: `AT-OPS-06`.

Requirement: Inspect and inventory the existing WD Red and other relevant disks before any destructive operation. Do not format or wipe them without explicit approval.

Work on this side: Prepare and verify the backend/operator runbook, scripts and evidence relevant to this feature. Coordinate infrastructure actions with Emad and the responsible operator. The design package itself performs no production deployment, disk formatting or import.

Reference authorization: `deployment_operator`. Actual grants, AND conditions and scope are defined by OpenAPI x-permission and server policies; a descriptive cross-cutting label is not an open grant.

Dependencies and gate: No additional business gate recorded; authorization and scope still apply.

Related tables: No dedicated table; this is shared presentation, validation or operating behavior.

Contract operations:

No separate endpoint; apply the shared behavior or runbook.

Planned paths:

- `ops/runbooks/DISK_INSPECTION_AR.md`

Acceptance: Record the disk inventory and protect/copy existing content before any approved change; the design package performs no disk or database modification.

Relevant checks: happy path, invalid/missing data, precision and size boundaries, permission/scope denial, duplicate/concurrent requests when writing, and network/database failure without simulated success. Verify workflow effects, not merely the presence of a file. Record evidence against `AT-OPS-06`.

Source: C p. 15; B p. 3-4,18,20-22. Source requirement state: `IN_SCOPE`. Implementation state in this package: **PLANNED**.
