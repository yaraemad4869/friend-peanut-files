# Use Case Catalog — 128 Requirements

The use-case diagram is an overview. This catalog gives every feature its own UC/AT trace. Reference permissions are descriptive; actual action, scope, channel and MFA rules are enforced server-side. Screens are source-guide references, not claims of existing implementation.

## UC-UI-01 Arabic RTL interface

Feature `UI-01`; acceptance `AT-UI-01`; sprint `S0`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Provide Arabic headings, fields, tables and navigation with correct bidirectional handling of text, numbers and Latin item codes.

Success postcondition: Verify a screen, table and printed document containing Arabic, numbers and Latin codes without clipping or incorrect ordering.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: 2, 21, 54 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-02 Navigation sidebar

Feature `UI-02`; acceptance `AT-UI-02`; sprint `S0`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Provide a persistent right-side navigation shell for the home page, notifications, settings and user profile.

Success postcondition: Each navigation destination is reachable once, and the current destination is clearly identified.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: 2, 85, 86, 87 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-03 Home page and five business sections

Feature `UI-03`; acceptance `AT-UI-03`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`authenticated`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: After authentication, show Agriculture, Manufacturing, Inventory, Finance and Reports. Use the current permission profile to hide inaccessible sections.

Success postcondition: A warehouse user sees only permitted sections, and the backend rejects a direct request to an unauthorized section.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getMyPermissions`

Screen guide pages: 2 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-04 Consistent section identity

Feature `UI-04`; acceptance `AT-UI-04`; sprint `S0`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use consistent visual identities for the five business sections while keeping document states understandable without relying on color alone.

Success postcondition: The same section retains its visual identity, and status remains distinguishable using text or another accessible indication.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: 2, 3, 21, 54, 77 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-05 Real connection status

Feature `UI-05`; acceptance `AT-UI-05`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show a persistent connection indicator driven by the canonical liveness/readiness endpoints. Distinguish API reachability from authenticated data readiness.

Success postcondition: Disconnecting the network changes the indicator and reports a failed save without displaying false success.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getLiveness`, `getReadiness`

Screen guide pages: 2, 87 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-06 Search and filters

Feature `UI-06`; acceptance `AT-UI-06`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`resource_policy`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Support text search and applicable date, warehouse, factory, item and status filters. Normalize Arabic search text consistently while retaining original display names.

Success postcondition: Approved alternative spellings find the same item, and screen results and exports apply the same filters and scope.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `searchItemAliases`

Screen guide pages: 18, 46, 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-07 Printing and report export

Feature `UI-07`; acceptance `AT-UI-07`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`*.print / *.export`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Print documents and reports, and export authorized reports to CSV and XLSX with the same filters and access scope.

Success postcondition: The output matches the selected filters and permitted scope, and Arabic text renders correctly.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `printStockDocument`, `exportReport`

Screen guide pages: 18, 79, 81 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-08 Permission-aware actions

Feature `UI-08`; acceptance `AT-UI-08`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`action_policy`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Display create, edit, submit, approve, post and reverse actions according to the current permission profile and document state. The backend must independently enforce authorization.

Success postcondition: A direct request for a hidden or unauthorized action is rejected without changing business data.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getMyPermissions`

Screen guide pages: 82, 84 Related location in the screen guide; not proof of a complete implementation. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-UI-09 Arabic user-facing errors

Feature `UI-09`; acceptance `AT-UI-09`; sprint `S0`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Return a stable error code and the canonical Problem Details messageAr field for user-facing explanations. The working documentation is English; the product interface remains Arabic.

Success postcondition: An issue above available stock returns INSUFFICIENT_STOCK and an appropriate Arabic message without exposing internal exceptions.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 3; B p. 12,17. State: PLANNED.

## UC-AUTH-01 Login and logout

Feature `AUTH-01`; acceptance `AT-AUTH-01`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`public`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Authenticate with a username and password through the server-managed authentication flow. Logout revokes the session and prevents reuse.

Success postcondition: After logout, protected requests using the former session fail.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getCsrfToken`, `login`, `logout`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-02 Mandatory first password change

Feature `AUTH-02`; acceptance `AT-AUTH-02`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`self`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Require a newly provisioned or administratively reset account to change its password before normal application access.

Success postcondition: A user cannot open inventory or another protected module before completing the required password change.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `changePassword`, `adminResetPassword`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-03 Account status management

Feature `AUTH-03`; acceptance `AT-AUTH-03`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Manage Active, Inactive and Locked states. Preallocate exactly 15 account slots and activate only approved pilot users.

Success postcondition: Deactivating an active account invalidates its access and sessions immediately.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listUsers`, `setUserStatus`, `setRemoteAccess`, `adminResetPassword`

Screen guide pages: 82 Related location in the screen guide; not proof of a complete implementation. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-04 Account lockout and login history

Feature `AUTH-04`; acceptance `AT-AUTH-04`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage (view log)`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Lock an account after five consecutive failed attempts under the approved unlock policy. Record successful and failed attempts with restricted security metadata.

Success postcondition: The fifth consecutive failure locks the account; the documented unlock process and audit history are verified before handover.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `login`, `setUserStatus`, `listLoginAttempts`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-05 TOTP multifactor authentication

Feature `AUTH-05`; acceptance `AT-AUTH-05`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`self / users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Implement real authenticator enrollment, verification, recovery and replay prevention. Require MFA for sensitive privileges and external access.

Success postcondition: A user holding a sensitive privilege cannot complete the protected workflow using only a password or an expired verification code.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `setupMfa`, `verifyMfa`, `recoverMfa`, `regenerateRecoveryCodes`, `stepUpMfa`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-06 Session management and revocation

Feature `AUTH-06`; acceptance `AT-AUTH-06`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: List authorized session metadata and allow administrative revocation. Revoke sessions when an account is locked, deactivated or otherwise invalidated.

Success postcondition: A revoked device session fails on its next request rather than remaining usable until the session expiry time.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `logout`, `revokeUserSessions`, `listUserSessions`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-07 Roles and action permissions

Feature `AUTH-07`; acceptance `AT-AUTH-07`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Maintain assignable roles and distinct read, create, edit, submit, approve, post, reverse, print and export permissions.

Success postcondition: Changing a role changes backend authorization decisions; access to a section does not automatically grant every action.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getMyPermissions`, `setUserRoles`, `listPermissions`, `listRoles`, `getRoles`, `createRoles`, `updateRoles`, `setRolePermissions`

Screen guide pages: 84 Related location in the screen guide; not proof of a complete implementation. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-08 Warehouse, factory and department scope

Feature `AUTH-08`; acceptance `AT-AUTH-08`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Restrict resource access by the approved warehouse, factory or department scope across reads, writes, reports and exports.

Success postcondition: An officer scoped to the peeling warehouse cannot retrieve an Al Oweinat document by supplying its identifier directly.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getMyPermissions`, `setUserScopes`

Screen guide pages: 84 Related location in the screen guide; not proof of a complete implementation. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-09 Factory operator assignments

Feature `AUTH-09`; acceptance `AT-AUTH-09`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Assign Factory 1 or Factory 2 operating privileges to existing accounts within the fixed 15 slots. Management must approve operator identities.

Success postcondition: Assigning an operator creates no sixteenth account and does not automatically grant access to the other factory.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getMyPermissions`, `listUsers`, `setUserRoles`, `listFactories`

Screen guide pages: 84 Related location in the screen guide; not proof of a complete implementation. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-10 Individual main-user permissions

Feature `AUTH-10`; acceptance `AT-AUTH-10`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`users.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Do not assume the three main users have identical powers. Their detailed permission matrix requires approval, with read-only access as the provisional baseline.

Success postcondition: After approval, test the permissions and scopes of each main user independently.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getMyPermissions`, `listUsers`, `setUserRoles`

Screen guide pages: 84 Related location in the screen guide; not proof of a complete implementation. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-AUTH-11 My profile and security settings

Feature `AUTH-11`; acceptance `AT-AUTH-11`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`self`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show the current user's name, roles and scopes, and provide the approved password and MFA self-service workflows.

Success postcondition: A user changes only their own security settings and cannot enlarge their assigned scope through the profile interface.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `changePassword`, `getMe`

Screen guide pages: 86 Related location in the screen guide; not proof of a complete implementation. Source: C p. 4; B p. 10,12,17,18. State: PLANNED.

## UC-MD-01 Item master catalog

Feature `MD-01`; acceptance `AT-MD-01`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Maintain unique codes, Arabic names, aliases, categories, grades, types, approved units, buying/selling/manufacturing flags, lot tracking, status and notes.

Success postcondition: Reject duplicate item codes and preserve a separate code for each approved physical item and grade.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listItems`, `getItems`, `createItems`, `updateItems`

Screen guide pages: 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-02 Item category hierarchy

Feature `MD-02`; acceptance `AT-MD-02`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Represent export-sorted, locally sorted, Baladi, NC, seed, Rojekt, peeled, roasted, by-product and packaging groups according to approved catalog data.

Success postcondition: The category hierarchy matches the approved groups and contains no invented Rojekt grades.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listItemCategories`, `getItemCategories`, `createItemCategories`, `updateItemCategories`

Screen guide pages: 15, 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-03 Alternative item-name search

Feature `MD-03`; acceptance `AT-MD-03`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Resolve approved Arabic alternative spellings to the same item identifier, code, history and balance.

Success postcondition: Searching either approved spelling returns the same item rather than creating another item or balance.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `addItemAlias`, `searchItemAliases`

Screen guide pages: 15, 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-04 Separate similar item identities

Feature `MD-04`; acceptance `AT-MD-04`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Keep peeled grades 1, 2 and 3 distinct from roasted grades 1, 2 and 3. Keep red skin distinct from shell and other by-products.

Success postcondition: Posting roasted grade 1 does not change peeled grade 1 or either shell/skin balance.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listItems`, `getItems`, `createItems`, `updateItems`

Screen guide pages: 15, 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-05 Create approved seed items

Feature `MD-05`; acceptance `AT-MD-05`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Allow an authorized user to add a seed item after all mandatory catalog and unit information is complete.

Success postcondition: A valid new seed item can be selected in a document, while an unauthorized user cannot create it.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listItems`, `getItems`, `createItems`, `updateItems`

Screen guide pages: 36, 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-06 Hold unapproved Rojekt grades

Feature `MD-06`; acceptance `AT-MD-06`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Keep the Rojekt category available without fabricating grades, items or opening balances before management approval.

Success postcondition: The category remains empty of invented grades and clearly indicates its pending decision.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listItems`, `getItems`, `createItems`, `updateItems`, `listItemCategories`, `getItemCategories`, `createItemCategories`, `updateItemCategories`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-07 Deactivate items with history

Feature `MD-07`; acceptance `AT-MD-07`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Deactivate items that have transaction history instead of deleting them, preserving references and reporting integrity.

Success postcondition: Deleting a historically used item fails, while deactivation retains all existing transactions.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `deactivateItem`

Screen guide pages: 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-08 Four fixed operating warehouses

Feature `MD-08`; acceptance `AT-MD-08`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`warehouses.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use exactly four operating warehouses: Al Oweinat, Sorting Factory, Peeling Factory and Packaging Materials. Expose a read-only warehouse list.

Success postcondition: The database, selectors and reports expose the same four approved warehouses and no fifth warehouse.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listWarehouses`

Screen guide pages: 48, 76 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-09 Units and quantity conversion

Feature `MD-09`; acceptance `AT-MD-09`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`items.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use 1 TON = 1000 KG for mass items. Preserve entered units and the conversion factor snapshot, and keep the approved base quantity in KG for mass materials.

Success postcondition: Entering 2.5 TON produces exactly 2500.000 KG without floating-point drift.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listUnits`, `getUnits`, `createUnits`, `updateUnits`, `listUnitConversions`, `getUnitConversions`, `createUnitConversions`, `updateUnitConversions`

Screen guide pages: 69 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-10 Block pending packaging units

Feature `MD-10`; acceptance `AT-MD-10`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Block posting for packaging and other items with unapproved units. Do not invent a bag weight or force non-mass items into KG.

Success postcondition: Return UNIT_PENDING before changing stock and do not substitute an arbitrary weight for a bag or other unresolved unit.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listItems`, `getItems`, `createItems`, `updateItems`, `listUnits`, `getUnits`, `createUnits`, `updateUnits`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-11 Unified customers and suppliers

Feature `MD-11`; acceptance `AT-MD-11`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`parties.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Maintain one party record with its code, name, roles, contacts, address, tax data and status. A party can be both customer and supplier.

Success postcondition: Assign both roles to one party without duplicating the record or losing historical documents.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listParties`, `getParties`, `createParties`, `updateParties`

Screen guide pages: 39, 44, 74 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-12 Cost centers

Feature `MD-12`; acceptance `AT-MD-12`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Define approved agricultural, manufacturing, transport and other cost centers, and link recorded expenses to them.

Success postcondition: An expense references a valid cost center without activating an unapproved allocation policy.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listCostCenters`, `getCostCenters`, `createCostCenters`, `updateCostCenters`

Screen guide pages: 59 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-MD-13 Lots and batches

Feature `MD-13`; acceptance `AT-MD-13`; sprint `S1`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Create item-linked lots at receipt or production and retain their identity through balances and traceability. Resolve untracked items through the canonical system lot rule.

Success postcondition: A lot cannot be associated with another item, and its receipts, production and issues remain traceable without mixing identities.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listLots`, `getLots`, `createLots`, `updateLots`

Screen guide pages: 20, 46 Related location in the screen guide; not proof of a complete implementation. Source: C p. 5; B p. 7-10,12,15-17. State: PLANNED.

## UC-INV-01 Opening stock balances

Feature `INV-01`; acceptance `AT-INV-01`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.opening`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Record the item, warehouse, lot, entered quantity, unit, known value and opening date through an approved opening document. Responsible entry and approval roles remain a management decision.

Success postcondition: A new item starts without stock; opening stock has no effect before posting and is not duplicated on retry.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `postStockDocument`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-02 Purchase receipt

Feature `INV-02`; acceptance `AT-INV-02`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record purchased stock using linked purchase and stock receipt documents with supplier provenance.

Success postcondition: Posting the receipt increases stock once and retains the supplier/source reference.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`

Screen guide pages: 17, 42 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-03 Harvest receipt

Feature `INV-03`; acceptance `AT-INV-03`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Link harvested quantity to the season, work unit, item, lot and receiving warehouse.

Success postcondition: The same harvest is not added once by Agriculture and again independently by Inventory.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `listHarvestReceipts`, `getHarvestReceipts`, `createHarvestReceipts`, `updateHarvestReceipts`, `submitHarvestReceipt`, `approveHarvestReceipt`, `rejectHarvestReceipt`, `cancelHarvestReceipt`, `postHarvestReceipt`, `reverseHarvestReceipt`

Screen guide pages: 28, 37 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-04 Production receipt

Feature `INV-04`; acceptance `AT-INV-04`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`system`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Generate actual production output receipts through the owning manufacturing posting workflow and its destination warehouse.

Success postcondition: If any required output fails, the entire posting, including raw-material issues, rolls back.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`

Screen guide pages: 11, 16 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-05 Production material issue

Feature `INV-05`; acceptance `AT-INV-05`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Issue raw material from an identified warehouse and lot to a specific production order through the owning workflow.

Success postcondition: The order-linked issue is not repeated by a second automatic issue when the order is posted or closed.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`

Screen guide pages: 16 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-06 Agricultural input issue

Feature `INV-06`; acceptance `AT-INV-06`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Issue seeds or fertilizer to a stage within a work unit with an explicit agricultural source reference.

Success postcondition: The stage issue reduces the same Al Oweinat stock balance and is linked to stage input and cost records once.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `issueAgriculturalInput`

Screen guide pages: 23, 35, 36 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-07 Sales stock issue

Feature `INV-07`; acceptance `AT-INV-07`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Issue goods against a sales document and validate stock availability before posting.

Success postcondition: A sale above available stock is rejected without a partial issue or an incorrect balance reduction.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`

Screen guide pages: 43 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-08 Atomic warehouse transfer

Feature `INV-08`; acceptance `AT-INV-08`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.transfer`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use one transfer document to subtract from the source and add to the destination in a single transaction.

Success postcondition: A successful transfer preserves total quantity; a destination failure restores the source through transaction rollback.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `postStockDocument`

Screen guide pages: 47, 49 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-09 Purchase and sales returns

Feature `INV-09`; acceptance `AT-INV-09`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Determine the correct issue/receipt direction from the return type and link the return to its original document. Validate cumulative returned quantities.

Success postcondition: Reject a return exceeding the original eligible quantity after previous returns are included.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-10 Physical stock count

Feature `INV-10`; acceptance `AT-INV-10`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.count`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Capture a reference snapshot, enter actual counts and create an approved adjustment workflow for differences. Handle intervening movements under the documented cutoff rule.

Success postcondition: Movements during counting do not produce duplicate or stale adjustments, and the reference cutoff is visible.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `listStockCounts`, `getStockCounts`, `createStockCounts`, `updateStockCounts`, `setStockCountLines`, `finalizeStockCount`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-11 Stock adjustments

Feature `INV-11`; acceptance `AT-INV-11`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.adjust`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Correct stock using a reasoned, authorized adjustment document rather than editing a balance cell.

Success postcondition: Every balance correction has a source document, reason and approval; editing a displayed cell cannot directly change stock.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `postStockDocument`, `finalizeStockCount`

Screen guide pages: 49 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-12 Intermediate-product stock movement

Feature `INV-12`; acceptance `AT-INV-12`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Receive and later issue Nesba only for the STORED path, preserving item, lot and source-stage identity.

Success postcondition: DIRECT creates no artificial intermediate stock, while STORED creates correctly linked receipt and issue movements.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `createStockDocument`, `postStockDocument`

Screen guide pages: 13 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-13 Reverse posted stock documents

Feature `INV-13`; acceptance `AT-INV-13`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.reverse`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Create a new inverse document after checking permissions, availability and downstream dependencies. Preserve the original posted document unchanged.

Success postcondition: Reversing a transfer reverses both sides atomically, and a second reversal of the same original is rejected.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `reverseStockDocument`

Screen guide pages: 47 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-14 Document approval and posting lifecycle

Feature `INV-14`; acceptance `AT-INV-14`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.submit / approve / post`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use DRAFT, SUBMITTED, APPROVED and POSTED transitions, with rejection/cancellation before posting and a separate reversal after posting.

Success postcondition: Reject posting directly from a draft and record the actor and time of each authorized transition.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `updateStockDocument`, `submitStockDocument`, `approveStockDocument`, `rejectStockDocument`, `cancelStockDocument`, `postStockDocument`, `reverseStockDocument`

Screen guide pages: 4, 10 Related location in the screen guide; not proof of a complete implementation. Source: C p. 6; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-15 Stock availability and negative-stock exception

Feature `INV-15`; acceptance `AT-INV-15`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.allow_negative`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Reject issues above availability by default. An exception requires an explicit override request, stock.allow_negative, a nonempty reason and an audit event.

Success postcondition: Twenty concurrent issues cannot consume more than available stock without an explicitly authorized and recorded exception.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `postStockDocument`

Screen guide pages: 46 Related location in the screen guide; not proof of a complete implementation. Source: C p. 7; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-16 Idempotent posting

Feature `INV-16`; acceptance `AT-INV-16`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Prevent double-clicks and network retries from creating a second stock effect. Bind the key to the user, concrete route and request hash.

Success postcondition: The same document and request key produce one committed effect even when identical requests arrive concurrently.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `submitStockDocument`, `approveStockDocument`, `rejectStockDocument`, `cancelStockDocument`, `postStockDocument`, `reverseStockDocument`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 7; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-17 Current stock balances

Feature `INV-17`; acceptance `AT-INV-17`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show balances by item, warehouse and lot under the user's permitted scope and applicable filters.

Success postcondition: The ledger aggregate, stored balance cache and displayed report reconcile for the same scope and point in time.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `getStockBalances`

Screen guide pages: 45, 46, 49 Related location in the screen guide; not proof of a complete implementation. Source: C p. 7; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-18 Item movement ledger

Feature `INV-18`; acceptance `AT-INV-18`; sprint `S2`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show each signed movement, document reference and running balance with deterministic ordering and pagination.

Success postcondition: Opening, movement and closing balances remain correct across pages, including movements before the selected period.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `getStockLedger`

Screen guide pages: 47 Related location in the screen guide; not proof of a complete implementation. Source: C p. 7; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-19 Document printing

Feature `INV-19`; acceptance `AT-INV-19`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.print`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Print each approved document layout with its identifier, effective status, historical snapshots and relevant details.

Success postcondition: The print reflects historical values and clearly distinguishes the original posted document from its reversal.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `listStockDocuments`, `getStockDocument`, `printStockDocument`

Screen guide pages: 81 Related location in the screen guide; not proof of a complete implementation. Source: C p. 7; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-INV-20 Document attachments

Feature `INV-20`; acceptance `AT-INV-20`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Attach approved images or files, such as scanned delivery notes, using validated size/type/signature rules and controlled storage.

Success postcondition: Downloading an attachment requires access to its parent document, and allowed sizes and file types are documented and tested.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `uploadAttachment`, `downloadAttachment`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 7; B p. 5-6,10-12,15-17. State: PLANNED.

## UC-F1-01 Create a sorting production order

Feature `F1-01`; acceptance `AT-F1-01`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Capture the order number, factory, date, responsible operator, raw inputs, stages, outputs, losses, destination, costs, state and notes.

Success postcondition: Save a complete draft with valid raw-material and warehouse references without changing stock.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`

Screen guide pages: 4, 8 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F1-02 Sorting raw-material inputs

Feature `F1-02`; acceptance `AT-F1-02`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Identify each input by its actual item code, source warehouse, lot, quantity, unit, available cost information and operating date.

Success postcondition: Reject a lot outside the user's permitted warehouse or an issue above available quantity.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionInputs`

Screen guide pages: 4, 17 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F1-03 Multiple sorting outputs

Feature `F1-03`; acceptance `AT-F1-03`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record the approved export grades, local grades and actual by-products as independent item and lot lines.

Success postcondition: Producing two export grades and shell creates separate balances linked to the same production order.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionOutputs`

Screen guide pages: 4, 15 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F1-04 Sorting material reconciliation

Feature `F1-04`; acceptance `AT-F1-04`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.approve`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Compare external input with final outputs, approved losses, closing work in progress and unexplained differences. Require a reason and approval for unresolved differences.

Success postcondition: The example of 40000 input against 37300, 1200 and 800 identifies a 700 KG difference instead of marking the order reconciled.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `getProductionReconciliation`

Screen guide pages: 20 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F1-05 Sorting loss tracking

Feature `F1-05`; acceptance `AT-F1-05`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record loss quantity and percentage for each run while distinguishing impurities and reusable intermediate material.

Success postcondition: Use a stated percentage denominator and do not automatically classify reusable Dosh or Nesba as final loss.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionLosses`

Screen guide pages: 18, 20 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F1-06 Recorded sorting costs

Feature `F1-06`; acceptance `AT-F1-06`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Record labor, energy, equipment and additional costs against the order. Allocation across outputs remains subject to accountant approval.

Success postcondition: Save recorded costs without applying a relative-sales-value allocation or another unapproved method.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionCosts`

Screen guide pages: 5, 7 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F1-07 Atomic sorting production posting

Feature `F1-07`; acceptance `AT-F1-07`; sprint `S4`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.post`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use the common posting service to issue inputs and receive actual outputs atomically through the manufacturing workflow.

Success postcondition: A retry or line failure creates neither a duplicate material issue nor production received without the corresponding inputs.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `submitProductionOrder`, `approveProductionOrder`, `rejectProductionOrder`, `cancelProductionOrder`, `postProductionOrder`, `reverseProductionOrder`

Screen guide pages: 4, 16 Related location in the screen guide; not proof of a complete implementation. Source: C p. 8; B p. 12-13. State: PLANNED.

## UC-F2-01 Select the exact peeling raw-item code

Feature `F2-01`; acceptance `AT-F2-01`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Select approved raw grades and types by their actual item code, avoiding confusion with roasted or final peeled products.

Success postcondition: A user selects an approved raw code, and a similar display name cannot substitute another item identity.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionInputs`

Screen guide pages: 10, 75 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-02 Oven stage

Feature `F2-02`; acceptance `AT-F2-02`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record stage input, output, loss quantity/percentage, date, labor, energy, equipment costs and notes.

Success postcondition: 5000 KG input and 4750 KG output yield 250 KG loss and a 5 percent stage-loss rate.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`

Screen guide pages: 12 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-03 Peeling machine stage

Feature `F2-03`; acceptance `AT-F2-03`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record only actual approved outputs, including roasted grades, distinct shell/skin/by-products and Nesba. Keep the machine identity separate from the rejected output item.

Success postcondition: Reconcile actual outputs with input without treating the machine's name as a stock item.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`

Screen guide pages: 13 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-04 Direct Nesba routing

Feature `F2-04`; acceptance `AT-F2-04`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Pass Nesba directly to second sorting as an internal material-flow link without receiving it into warehouse stock.

Success postcondition: The DIRECT path creates no artificial Nesba stock receipt or issue.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`, `addProductionOutputs`, `postProductionStage`

Screen guide pages: 13 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-05 Stored Nesba routing

Feature `F2-05`; acceptance `AT-F2-05`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Receive Nesba as a traceable intermediate item and issue it later for second sorting through the owning stage workflow.

Success postcondition: The actual receipt precedes the issue and is not fabricated only when the overall order closes.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`, `addProductionOutputs`, `postProductionStage`

Screen guide pages: 13 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-06 Explicit Nesba path selection

Feature `F2-06`; acceptance `AT-F2-06`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Require an explicit DIRECT or STORED selection for the relevant production flow; do not select a default path silently.

Success postcondition: The stage cannot post before its Nesba path has been explicitly selected.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`

Screen guide pages: 13 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-07 Second sorting

Feature `F2-07`; acceptance `AT-F2-07`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Separate rejected Zalat from reusable recovered peanuts, and record actual quantities and justified loss.

Success postcondition: Nesba input equals recorded second-sort outputs plus documented loss; the rejected item is not confused with the machine name.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`, `addProductionOutputs`

Screen guide pages: 13, 14 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-08 Recovered-product reprocessing

Feature `F2-08`; acceptance `AT-F2-08`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Create a new order linked to a recovered source output, its lot and the exact quantity allocated under a lock.

Success postcondition: Cumulative reprocessing allocations cannot exceed the recovered quantity and cannot create a reference cycle.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `createReprocessingOrder`

Screen guide pages: 13 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-09 Prevent intermediate double counting

Feature `F2-09`; acceptance `AT-F2-09`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Treat Nesba and recovered peanuts as intermediate flows rather than counting them again alongside the final goods that consume them.

Success postcondition: A final production report does not add both consumed intermediates and their resulting final output as separate final production.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionOutputs`, `submitProductionOrder`, `approveProductionOrder`, `rejectProductionOrder`, `cancelProductionOrder`, `postProductionOrder`, `reverseProductionOrder`, `postProductionStage`, `getProductionReconciliation`

Screen guide pages: 14, 78, 80 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-10 Production and reprocessing chain

Feature `F2-10`; acceptance `AT-F2-10`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show original orders, stages, intermediate flows, recovered quantities and reprocessing orders as one traceable chain.

Success postcondition: Trace final output back through reprocessing to its original raw material and lot.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `getProductionChain`

Screen guide pages: 14 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-11 Stage and order reconciliation

Feature `F2-11`; acceptance `AT-F2-11`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.approve`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Reconcile each stage's input, output and loss before its approval, then reconcile the complete order without double counting.

Success postcondition: An apparently balanced overall total cannot conceal an unbalanced oven or sorting stage.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `listProductionStages`, `getProductionStages`, `createProductionStages`, `updateProductionStages`, `addProductionLosses`, `postProductionStage`, `getProductionReconciliation`

Screen guide pages: 12, 13, 14 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-F2-12 Recorded peeling and reprocessing costs

Feature `F2-12`; acceptance `AT-F2-12`; sprint `S5`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`mfg.create`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Capture approved raw, oven, energy, labor, equipment, additional and reprocessing costs without activating an unapproved allocation policy.

Success postcondition: Recovered material is not charged twice, and output cost-allocation rules remain disabled until approved.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listProductionOrders`, `getProductionOrders`, `createProductionOrders`, `updateProductionOrders`, `addProductionCosts`

Screen guide pages: 10, 12, 14 Related location in the screen guide; not proof of a complete implementation. Source: C p. 9; B p. 8-10,13. State: PLANNED.

## UC-AGR-01 Agricultural warehouse operations

Feature `AGR-01`; acceptance `AT-AGR-01`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.store`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Use the same Al Oweinat inventory for agricultural seeds, fertilizers, purchases, balances, receipts and stage issues, including documented agricultural sorting outputs where approved.

Success postcondition: Agriculture and Inventory report and reduce the same stock balance rather than maintaining competing balances.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `getStockBalances`

Screen guide pages: 34, 35, 36 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-02 Agricultural seasons

Feature `AGR-02`; acceptance `AT-AGR-02`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Create seasons with valid dates and associate work units and harvest with their actual season. Financial closure requires its own approved workflow.

Success postcondition: Every work unit and harvest receipt belongs to the correct season without mixing season data.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listAgriSeasons`, `getAgriSeasons`, `createAgriSeasons`, `updateAgriSeasons`

Screen guide pages: 30 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-03 Work units called Bayft

Feature `AGR-03`; acceptance `AT-AGR-03`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Create each work unit within a season. The business meaning and naming of Bayft must be confirmed before finalizing its operational model.

Success postcondition: One approved work unit can contain multiple distinct stages according to the agreed model.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listAgriWorkUnits`, `getAgriWorkUnits`, `createAgriWorkUnits`, `updateAgriWorkUnits`

Screen guide pages: 23, 70 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-04 Flexible work-unit stages

Feature `AGR-04`; acceptance `AT-AGR-04`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record stage name, sequence, dates, responsible operator, inputs, labor, equipment, expenses, status and notes without a hardcoded stage count.

Success postcondition: Adding a sixth stage does not require a code change or the creation of an artificial replacement work unit.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listAgriStages`, `getAgriStages`, `createAgriStages`, `updateAgriStages`

Screen guide pages: 23, 70 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-05 Stage inputs

Feature `AGR-05`; acceptance `AT-AGR-05`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Link consumed seeds and fertilizer to the agricultural stage through traceable stock issue documents and approved units.

Success postcondition: A stage input creates one traceable stock issue and is not charged again through a second agricultural record.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `issueAgriculturalInput`

Screen guide pages: 23, 35, 36 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-06 Equipment register

Feature `AGR-06`; acceptance `AT-AGR-06`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.equipment`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Maintain the approved equipment register with identity, status and information needed for agricultural usage tracking.

Success postcondition: An authorized user selects a valid active equipment item, and historical usage remains identifiable after deactivation.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listEquipment`, `getEquipment`, `createEquipment`, `updateEquipment`

Screen guide pages: 26, 71 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-07 Equipment usage

Feature `AGR-07`; acceptance `AT-AGR-07`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.equipment`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record actual equipment usage, hours, cost and agricultural stage references without duplicating the underlying expense.

Success postcondition: The same usage contributes once to stage costs and retains its equipment and source-expense references.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listEquipmentUsage`, `getEquipmentUsage`, `createEquipmentUsage`, `updateEquipmentUsage`

Screen guide pages: 26 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-08 Agricultural cash account

Feature `AGR-08`; acceptance `AT-AGR-08`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.cash`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Use the agricultural cash account as part of the unified finance source, with the relevant cash permissions and agricultural scope.

Success postcondition: A receipt or payment appears once in the shared cash history and is not deducted again by the agricultural module.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `getAgriculturalCash`, `listCashBankAccounts`, `getCashBankAccounts`, `createCashBankAccounts`, `updateCashBankAccounts`

Screen guide pages: 22, 29, 33 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-09 Transport vehicles and trips

Feature `AGR-09`; acceptance `AT-AGR-09`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.transport`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Maintain vehicles and record trips, dates, loads, costs and applicable stage/document/expense references.

Success postcondition: A trip remains linked to its source activity and its cost is not counted twice in finance and agricultural totals.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listTransportVehicles`, `getTransportVehicles`, `createTransportVehicles`, `updateTransportVehicles`, `listTransportTrips`, `getTransportTrips`, `createTransportTrips`, `updateTransportTrips`

Screen guide pages: 32 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-10 Harvest receiving

Feature `AGR-10`; acceptance `AT-AGR-10`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.harvest`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record harvested item, lot, quantity, work-unit stage, season and receiving warehouse through a single linked receipt workflow.

Success postcondition: Posting harvest increases the destination stock once and keeps the season and work-unit lineage intact.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `listHarvestReceipts`, `getHarvestReceipts`, `createHarvestReceipts`, `updateHarvestReceipts`, `submitHarvestReceipt`, `approveHarvestReceipt`, `rejectHarvestReceipt`, `cancelHarvestReceipt`, `postHarvestReceipt`, `reverseHarvestReceipt`

Screen guide pages: 28, 37 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-AGR-11 Recorded agricultural costs

Feature `AGR-11`; acceptance `AT-AGR-11`; sprint `S6`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`agri.view`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Aggregate approved recorded expenses and usage costs by season, work unit and stage. Per-feddan or per-ton allocation depends on accountant approval.

Success postcondition: Show recorded totals separately and do not present a final allocated unit cost before its basis has been approved.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `getAgriculturalCosts`

Screen guide pages: 24, 25, 37 Related location in the screen guide; not proof of a complete implementation. Source: C p. 10; B p. 10,13,16-17. State: PLANNED.

## UC-FIN-01 Cash and bank accounts

Feature `FIN-01`; acceptance `AT-FIN-01`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.cash`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Maintain approved cash/bank accounts and their receipt, payment and transfer documents using one finance source.

Success postcondition: A cash transfer is traceable on both sides and does not create a duplicate cash effect through another module.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listCashBankAccounts`, `getCashBankAccounts`, `createCashBankAccounts`, `updateCashBankAccounts`, `listFinancialDocuments`, `getFinancialDocuments`, `createFinancialDocuments`, `updateFinancialDocuments`, `submitFinancialDocuments`, `approveFinancialDocuments`, `rejectFinancialDocuments`, `cancelFinancialDocuments`, `postFinancialDocuments`, `reverseFinancialDocuments`

Screen guide pages: 56, 67 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-02 Party financial statements

Feature `FIN-02`; acceptance `AT-FIN-02`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show authorized customer and supplier activity, open items, settlements and balances from the unified party and finance records.

Success postcondition: A party's statement reconciles with its source documents, and users lacking finance permission cannot see financial balances.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getPartyStatement`

Screen guide pages: 57, 60, 66, 74 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-03 Expenses and payables

Feature `FIN-03`; acceptance `AT-FIN-03`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.expense`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Record approved expenses and outstanding obligations with valid cost centers, parties, payment links and the required approval policy.

Success postcondition: Recorded expense, paid and outstanding amounts remain traceable without duplicate cash deductions; unapproved approval limits are not invented.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listExpenses`, `getExpenses`, `createExpenses`, `updateExpenses`, `submitExpenses`, `approveExpenses`, `rejectExpenses`, `cancelExpenses`, `postExpenses`, `reverseExpenses`

Screen guide pages: 58, 61 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-04 Activity cost summaries

Feature `FIN-04`; acceptance `AT-FIN-04`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Group recorded costs by approved cost centers and operational activity without assuming an unapproved allocation method.

Success postcondition: The activity total reconciles to the underlying approved records and does not count a linked expense twice.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listCostCenters`, `getCostCenters`, `createCostCenters`, `updateCostCenters`, `listExpenses`, `getExpenses`, `createExpenses`, `updateExpenses`

Screen guide pages: 55, 59 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-05 Chart of accounts

Feature `FIN-05`; acceptance `AT-FIN-05`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Maintain the accountant-approved account hierarchy, account types and postable-account flags. The final chart requires approval.

Success postcondition: Reject invalid account hierarchy changes and prevent journal posting to a non-postable account or an unapproved placeholder chart.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listAccounts`, `getAccounts`, `createAccounts`, `updateAccounts`

Screen guide pages: 62 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-06 Manual journal entries

Feature `FIN-06`; acceptance `AT-FIN-06`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.post`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Create manual journal lines with debit/credit amounts, account and cost-center references, and enforce exact decimal balance before posting.

Success postcondition: Reject an unbalanced journal; every line has exactly one positive side, and a valid balanced journal posts atomically.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listJournalEntries`, `getJournalEntries`, `createJournalEntries`, `updateJournalEntries`, `setJournalLines`, `submitJournalEntries`, `approveJournalEntries`, `rejectJournalEntries`, `cancelJournalEntries`, `postJournalEntries`, `reverseJournalEntries`

Screen guide pages: 63 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-07 Journal reversal

Feature `FIN-07`; acceptance `AT-FIN-07`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.reverse`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Correct a posted journal with a new balanced reversing entry and an explicit link and reason; preserve the original.

Success postcondition: The original is unchanged, the reversal balances, and repeated reversal or direct modification is rejected.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `reverseJournalEntries`

Screen guide pages: 63, 64 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-08 Open-item settlement

Feature `FIN-08`; acceptance `AT-FIN-08`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`finance.post`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Allocate approved receipts/payments to open receivable/payable items under ordered locks, preserving the outstanding amount and allocation history.

Success postcondition: Reject allocations above the payment or remaining debt, including concurrent attempts to settle the same outstanding amount twice.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listOpenItems`, `settleOpenItems`

Screen guide pages: 60, 66, 67 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-FIN-09 Hold automatic accounting

Feature `FIN-09`; acceptance `AT-FIN-09`; sprint `S7`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`disabled_by_policy`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Keep automatic postings from stock disabled until accounting, valuation, tax and currency rules have been approved and implemented.

Success postcondition: Posting a stock document generates no automatic journal while the strategy is disabled.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `runAutomaticAccounting`, `listPolicyDecisions`

Screen guide pages: 63, 64 Related location in the screen guide; not proof of a complete implementation. Source: C p. 11; B p. 13,15-18,21. State: PLANNED.

## UC-PS-01 Purchase documents

Feature `PS-01`; acceptance `AT-PS-01`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`purchase.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Capture supplier, items, quantities, prices and receiving warehouse, preserving snapshots and one linked stock-receipt workflow.

Success postcondition: Creating a receipt reference does not change stock before the canonical posting transition, and a retry cannot create another receipt.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `listPurchaseDocuments`, `getPurchaseDocuments`, `createPurchaseDocuments`, `updatePurchaseDocuments`, `setPurchaseLines`, `submitPurchaseDocuments`, `approvePurchaseDocuments`, `rejectPurchaseDocuments`, `cancelPurchaseDocuments`, `postPurchaseDocuments`, `reversePurchaseDocuments`

Screen guide pages: 42 Related location in the screen guide; not proof of a complete implementation. Source: C p. 12; B p. 14,17,21. State: PLANNED.

## UC-PS-02 Sales documents

Feature `PS-02`; acceptance `AT-PS-02`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`sales.create`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Capture customer, items, quantities, prices, source warehouse and lots, and coordinate one linked stock issue with availability checks.

Success postcondition: Repeated submission cannot produce a second stock issue for the same sale, and the issue source is explicit.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `listSalesDocuments`, `getSalesDocuments`, `createSalesDocuments`, `updateSalesDocuments`, `setSalesLines`, `submitSalesDocuments`, `approveSalesDocuments`, `rejectSalesDocuments`, `cancelSalesDocuments`, `postSalesDocuments`, `reverseSalesDocuments`

Screen guide pages: 43 Related location in the screen guide; not proof of a complete implementation. Source: C p. 12; B p. 14,17,21. State: PLANNED.

## UC-PS-03 Historical party snapshots

Feature `PS-03`; acceptance `AT-PS-03`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`cross_cutting_rule`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Preserve the party name, address and tax details used when the document was issued, independently of later master-data edits.

Success postcondition: Changing a customer's address does not change the historical snapshot on an existing sales document.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `listPurchaseDocuments`, `getPurchaseDocuments`, `createPurchaseDocuments`, `updatePurchaseDocuments`, `setPurchaseLines`, `submitPurchaseDocuments`, `approvePurchaseDocuments`, `rejectPurchaseDocuments`, `cancelPurchaseDocuments`, `postPurchaseDocuments`, `reversePurchaseDocuments`, `listSalesDocuments`, `getSalesDocuments`, `createSalesDocuments`, `updateSalesDocuments`, `setSalesLines`, `submitSalesDocuments`, `approveSalesDocuments`, `rejectSalesDocuments`, `cancelSalesDocuments`, `postSalesDocuments`, `reverseSalesDocuments`

Screen guide pages: 81 Related location in the screen guide; not proof of a complete implementation. Source: C p. 12; B p. 14,17,21. State: PLANNED.

## UC-PS-04 Hold automatic receivable/payable integration

Feature `PS-04`; acceptance `AT-PS-04`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`policy_pending`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Keep automatic linking of purchases and sales to financial open items disabled until the governing accounting rules are approved and tested.

Success postcondition: The automatic financial generation remains disabled until its decision and implementation tests are complete.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `runAutomaticAccounting`, `submitPurchaseDocuments`, `approvePurchaseDocuments`, `rejectPurchaseDocuments`, `cancelPurchaseDocuments`, `postPurchaseDocuments`, `reversePurchaseDocuments`, `submitSalesDocuments`, `approveSalesDocuments`, `rejectSalesDocuments`, `cancelSalesDocuments`, `postSalesDocuments`, `reverseSalesDocuments`, `listPolicyDecisions`

Screen guide pages: 60, 66 Related location in the screen guide; not proof of a complete implementation. Source: C p. 12; B p. 14,17,21. State: PLANNED.

## UC-PS-05 Invoice template approval

Feature `PS-05`; acceptance `AT-PS-05`; sprint `S3`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`policy_pending`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Treat the shown invoice layout as a reference until management and the accountant approve its final fields, layout and numbering.

Success postcondition: The final invoice template and required fields are explicitly approved before it is treated as an official production layout.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `getInvoiceTemplate`, `listPolicyDecisions`

Screen guide pages: 81 Related location in the screen guide; not proof of a complete implementation. Source: C p. 12; B p. 14,17,21. State: PLANNED.

## UC-REP-01 Warehouse balance report

Feature `REP-01`; acceptance `AT-REP-01`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show quantity by item, warehouse and lot at an explicit reference time under the caller's scope.

Success postcondition: The report equals the ledger aggregate for the same scope, units and point in time.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `getReportWarehouseBalances`

Screen guide pages: 45, 46, 79 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-02 Item movement report

Feature `REP-02`; acceptance `AT-REP-02`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show opening quantity, signed movements, document references and running/closing balances in stable order.

Success postcondition: Opening plus movements equals closing quantity, including across pagination and selected-period boundaries.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `getReportItemMovement`

Screen guide pages: 47 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-03 Receipts and issues report

Feature `REP-03`; acceptance `AT-REP-03`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Summarize receipts and issues by document type and source reference with correct reversal signs.

Success postcondition: A reversal is not reported as a new purchase or new production event.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `getReportReceiptsIssues`

Screen guide pages: 47 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-04 Warehouse transfer report

Feature `REP-04`; acceptance `AT-REP-04`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show source and destination warehouses, items, lots and quantities for each transfer.

Success postcondition: Each posted transfer has equal and opposite sides from the same atomic transaction.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `getReportStockTransfers`

Screen guide pages: 47 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-05 Stock-count differences report

Feature `REP-05`; acceptance `AT-REP-05`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show snapshot quantity, actual count, difference, cutoff and the linked adjustment document.

Success postcondition: Every applied difference is linked to its approved adjustment workflow and the count reference time is visible.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `getReportStockCounts`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-06 Factory 1 production report

Feature `REP-06`; acceptance `AT-REP-06`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Report sorting inputs, actual output grades, by-products, losses and relevant references.

Success postcondition: Final production is distinguished from intermediate and recycled material.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `getReportSortingProduction`

Screen guide pages: 18, 20, 79 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-07 Factory 2 production report

Feature `REP-07`; acceptance `AT-REP-07`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show oven, peeling, sorting and reprocessing flows with their stage and source links.

Success postcondition: Recovered material is not counted again as additional final output when it is consumed by a later stage.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `getReportPeelingProduction`

Screen guide pages: 14, 79 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-08 Production loss report

Feature `REP-08`; acceptance `AT-REP-08`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Report stage/order losses with a stated percentage denominator and separate treatment of impurities and intermediate material.

Success postcondition: A 250 KG oven loss from 5000 KG input is shown as 5 percent for that stage.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Shahanda / Ayman.

Contract operations: `getReportProductionLoss`

Screen guide pages: 18, 20 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-09 Nesba and recovered-product report

Feature `REP-09`; acceptance `AT-REP-09`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show intermediate quantity, selected path, stock movements, recovered allocations and remaining quantity.

Success postcondition: The reader can identify remaining intermediate stock without adding it to already counted final output.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Shahanda / Ayman.

Contract operations: `getReportNesbaRecovered`

Screen guide pages: 13, 14 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-10 Recorded production cost report

Feature `REP-10`; acceptance `AT-REP-10`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show recorded labor, energy, equipment and additional costs independently from unapproved allocated unit costs.

Success postcondition: Recorded costs remain visible even while output allocation or final unit cost is pending approval.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `getReportProductionCosts`

Screen guide pages: 5, 7 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-11 Agricultural cost report

Feature `REP-11`; acceptance `AT-REP-11`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Report season, stage and cost-center expenses and recorded operating costs.

Success postcondition: Do not present a final per-feddan or per-ton cost before its allocation basis is approved.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getReportAgriculturalCosts`

Screen guide pages: 25 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-12 Work-unit report

Feature `REP-12`; acceptance `AT-REP-12`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show the approved work-unit identity, status, stages, inputs and recorded costs.

Success postcondition: The report follows the agreed Bayft definition and reconciles with its constituent stages.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `getReportWorkUnits`

Screen guide pages: 23, 79 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-13 Equipment usage report

Feature `REP-13`; acceptance `AT-REP-13`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Report equipment use, dates, hours, costs and agricultural source references.

Success postcondition: The same equipment usage is not counted through both its usage record and the linked expense.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Ayman / Shahanda.

Contract operations: `getReportEquipmentUsage`

Screen guide pages: 26, 71 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-14 Transport trip report

Feature `REP-14`; acceptance `AT-REP-14`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Report trips, loads, costs and linked operating documents under the selected period and units.

Success postcondition: Reported totals reconcile to the same underlying trip records and filters.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getReportTransportTrips`

Screen guide pages: 32 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-15 Customer and supplier activity report

Feature `REP-15`; acceptance `AT-REP-15`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Show party activity and eligible documents/balances only under the required permissions.

Success postcondition: Financial balances are not disclosed to users who lack finance access.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `getReportPartyActivity`

Screen guide pages: 39, 44, 60, 66 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-16 Purchase and sales report

Feature `REP-16`; acceptance `AT-REP-16`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Report purchase/sales documents, quantities, recorded values and effective states.

Success postcondition: Draft or cancelled documents are not silently included in posted operational totals.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Ayman / Shahanda.

Contract operations: `getReportPurchaseSales`

Screen guide pages: 40, 42, 43 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-17 Finance and expense report

Feature `REP-17`; acceptance `AT-REP-17`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view + finance.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Expose authorized journals, expenses, payables and cash information using both reporting and finance permissions.

Success postcondition: Require reports.view and finance.view for the screen and every export format.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `getReportFinanceExpenses`

Screen guide pages: 61, 64, 65, 68 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-18 Executive operational reports

Feature `REP-18`; acceptance `AT-REP-18`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Provide management summaries constrained by each main user's actual permissions and resource scope.

Success postcondition: Financial indicators cannot bypass the access rules protecting their source data.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Yara / Emad; Flutter Ayman / Shahanda.

Contract operations: `getReportExecutiveReports`

Screen guide pages: 80 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-19 Dashboard KPIs

Feature `REP-19`; acceptance `AT-REP-19`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Compute approved database-backed indicators using the same date, warehouse, factory and item context as drill-down reports.

Success postcondition: Identical filters, source data and reference time yield consistent dashboard and detail totals.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Ayman / Shahanda.

Contract operations: `getReportDashboardKpis`

Screen guide pages: 78 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-REP-20 Report printing and export

Feature `REP-20`; acceptance `AT-REP-20`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`reports.export`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Provide permission-controlled printing, CSV and XLSX export using the report's existing filters and scope.

Success postcondition: Export does not broaden access or create/modify business records, and user text is protected against spreadsheet formula injection.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `exportReport`

Screen guide pages: 81 Related location in the screen guide; not proof of a complete implementation. Source: C p. 13; B p. 14,17,20. State: PLANNED.

## UC-SYS-01 Proposed approval notifications

Feature `SYS-01`; acceptance `AT-SYS-01`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`authenticated`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Propose notifications to approvers when documents are submitted and to owners after approval/rejection. This feature requires management approval.

Success postcondition: No notification or document link is sent outside the recipient's scope; the feature is not treated as approved merely because it appears in a design.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listNotifications`

Screen guide pages: 85 Related location in the screen guide; not proof of a complete implementation. Source: C p. 14; B p. 14-18. State: PLANNED.

## UC-SYS-02 Proposed stock alerts

Feature `SYS-02`; acceptance `AT-SYS-02`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`stock.view`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Propose low-stock or count-difference alerts with approved rules, recipients and repetition limits.

Success postcondition: An alert does not reserve or modify stock and respects the recipient's warehouse scope.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listNotifications`

Screen guide pages: 85 Related location in the screen guide; not proof of a complete implementation. Source: C p. 14; B p. 14-18. State: PLANNED.

## UC-SYS-03 Approved system settings

Feature `SYS-03`; acceptance `AT-SYS-03`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`settings.manage`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record approved policy configuration, its decision owner and effective version. Pending policies do not become active through an arbitrary settings edit.

Success postcondition: A settings change neither silently recalculates posted history nor activates an unapproved policy.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listSettings`, `getSettings`, `createSettings`, `updateSettings`, `listPolicyDecisions`, `approvePolicyDecision`

Screen guide pages: 87 Related location in the screen guide; not proof of a complete implementation. Source: C p. 14; B p. 14-18. State: PLANNED.

## UC-SYS-04 Document numbering

Feature `SYS-04`; acceptance `AT-SYS-04`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`system`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Allocate a unique sequential document number by document type and year within the approved transaction boundary.

Success postcondition: Concurrent creation does not duplicate numbers; the numbering format, year handling and permitted gaps are documented.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: 47, 63, 81 Related location in the screen guide; not proof of a complete implementation. Source: C p. 14; B p. 14-18. State: PLANNED.

## UC-SYS-05 Protected audit history

Feature `SYS-05`; acceptance `AT-SYS-05`; sprint `S8`.

Actor: Authenticated authorized employee; public/session-bootstrap behavior only where the contract explicitly permits it.

Preconditions: current account/session where required, applicable action/scope/channel permission (`audit.view`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Record actor, time, action, entity, safe before/after data, reason and the required restricted security metadata in an append-only audit trail.

Success postcondition: Every posting, reversal and permission change leaves an audit event without recording passwords, tokens or verification secrets.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Mayar / Yara; Flutter Ayman / Shahanda.

Contract operations: `listAuditEvents`

Screen guide pages: 83 Related location in the screen guide; not proof of a complete implementation. Source: C p. 14; B p. 14-18. State: PLANNED.

## UC-OPS-01 On-premises deployment

Feature `OPS-01`; acceptance `AT-OPS-01`; sprint `S8`.

Actor: Authorized operator/administrator and the assigned implementation team.

Preconditions: current account/session where required, applicable action/scope/channel permission (`deployment_operator`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Deploy PostgreSQL and the API on the internal Windows Server 2025 host; employee machines access the application over trusted HTTPS.

Success postcondition: An employee machine can access the API but cannot establish a direct PostgreSQL connection.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `getLiveness`, `getReadiness`

Screen guide pages: 87 Related location in the screen guide; not proof of a complete implementation. Source: C p. 15; B p. 3-4,18,20-22. State: PLANNED.

## UC-OPS-02 Private remote access

Feature `OPS-02`; acceptance `AT-OPS-02`; sprint `S8`.

Actor: Authorized operator/administrator and the assigned implementation team.

Preconditions: current account/session where required, applicable action/scope/channel permission (`deployment_operator`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Allow external access only through the approved VPN, account/device binding, MFA and application permissions while the factory server and internet are available.

Success postcondition: An external unapproved device or account cannot reach the application; an authorized user succeeds through the approved VPN path.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `listDevices`, `approveDevice`, `revokeDevice`, `setRemoteAccess`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 15; B p. 3-4,18,20-22. State: PLANNED.

## UC-OPS-03 Encrypted automatic backups

Feature `OPS-03`; acceptance `AT-OPS-03`; sprint `S8`.

Actor: Authorized operator/administrator and the assigned implementation team.

Preconditions: current account/session where required, applicable action/scope/channel permission (`deployment_operator`), valid source records, approved units/policies and entity version where relevant. Gate: `POLICY_APPROVAL_REQUIRED`.

Main flow: Use approved encrypted backups, a valid base backup plus continuous WAL for PITR, separate media and an off-server copy. Retention remains an explicit decision.

Success postcondition: Produce a valid recoverable backup with evidence of its time, location, encryption and approved retention policy.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 15; B p. 3-4,18,20-22. State: PLANNED.

## UC-OPS-04 Tested restoration

Feature `OPS-04`; acceptance `AT-OPS-04`; sprint `S8`.

Actor: Authorized operator/administrator and the assigned implementation team.

Preconditions: current account/session where required, applicable action/scope/channel permission (`deployment_operator`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Document and periodically test restoration to a separate environment before go-live and after relevant operational changes.

Success postcondition: Restore the database and required supporting assets, then verify balances, document counts, permissions and application usability.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 15; B p. 3-4,18,20-22. State: PLANNED.

## UC-OPS-05 Legacy data migration

Feature `OPS-05`; acceptance `AT-OPS-05`; sprint `S9`.

Actor: Authorized operator/administrator and the assigned implementation team.

Preconditions: current account/session where required, applicable action/scope/channel permission (`deployment_operator`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Inspect and back up the old system, extract, clean and map items/warehouses/parties, stage and validate data, reconcile a dry run and obtain approval before final import.

Success postcondition: No production import occurs before successful rehearsal, reconciliation and rollback planning; retain the original source.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: `createLegacyImport`, `validateLegacyImport`, `commitLegacyImport`

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 15; B p. 3-4,18,20-22. State: PLANNED.

## UC-OPS-06 Protect existing disks

Feature `OPS-06`; acceptance `AT-OPS-06`; sprint `S9`.

Actor: Authorized operator/administrator and the assigned implementation team.

Preconditions: current account/session where required, applicable action/scope/channel permission (`deployment_operator`), valid source records, approved units/policies and entity version where relevant. Gate: `NONE`.

Main flow: Inspect and inventory the existing WD Red and other relevant disks before any destructive operation. Do not format or wipe them without explicit approval.

Success postcondition: Record the disk inventory and protect/copy existing content before any approved change; the design package performs no disk or database modification.

Alternative/failure flows: reject missing/invalid/boundary input, denied scope, unavailable policy, stale version and duplicate-conflicting requests. An atomic mutation leaves no partial business effect on failure. A retry of an unknown result retains the same idempotency key/payload. Do not treat an operational or display-only requirement as a new posting action.

Owners/reviewers: Backend Emad / Mayar; Flutter Shahanda / Ayman.

Contract operations: Shared behavior/runbook; no dedicated endpoint.

Screen guide pages: No distinct source screen. No distinct screen is clearly identifiable in the guide; this may be a backend function. Source: C p. 15; B p. 3-4,18,20-22. State: PLANNED.
