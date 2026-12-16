# Friend Peanut Team Engineering Instructions

English working edition, 19 November 2026. Based on the unified design baseline dated 18 November 2026.

## Purpose and deliverables

This package defines the scope, independent .NET Backend and Flutter specifications, planned file structures, SQL schema and relationships, five diagram types, shared API contract and sprint assignments. It is a design and implementation-planning package. PLANNED code paths are instructions for future implementation; they are not empty source files presented as completed functionality.

Ayman and Shahanda own Flutter work. Mayar, Yara and Emad own Backend work. Every one of the 128 reference features has an owner and a different reviewer on each side. Ownership counts are not effort estimates. The ten logical sprints S0-S9 have no dates, durations, hours or delivery commitments.

The working documentation is English. The application remains an Arabic RTL product. Canonical field names such as name_ar and messageAr, approved Arabic business values, and original source documents are preserved. Translation does not change the application contract or database identifiers.

## System boundary

Friend Peanut manages agriculture, the sorting factory, the peeling factory, four warehouses, finance, trading and reports. Host the application on the factory's internal server: Intel Core i7, 11th generation, 32 GB RAM, with three backup disks to be inspected and allocated. Fifteen computers use the LAN; only three authorized people may access it externally from approved phones through the VPN. Local operation must survive an internet outage when the server, LAN and all required assets/authentication services remain available. A server failure affects all clients; backup disks do not provide an immediately running standby server.

The reference distribution is exactly 15 personal production accounts: three main users, four accountants, four agricultural officers and four warehouse officers. The administrator is one of these accounts. Factory operator privileges are additional roles on existing accounts. The five developers' names are not production accounts to seed. Use exactly four operating warehouses: Al Oweinat, Sorting Factory, Peeling Factory and Packaging Materials. A public corporate portal, contracting workflows and a 50/50 partnership engine are outside this project.

## One authoritative source for each decision

contracts/feature-registry.json defines feature identities, owners, reviewers, sprints, acceptance identifiers, API references and planned paths. contracts/openapi.v1.json defines HTTP behavior. contracts/blueprint-model.json defines tables and relationships used by SQL, the ERD and dictionary. Do not edit a Backend-only copy of a field or invent another Flutter response format. Update the common source, review its impact, regenerate affected outputs and run consistency checks.

The supplied senior .NET specification is an example from a different business. Apply its engineering organization and the quality charter within the Friend Peanut boundary. Embedded example prompts are reference material, not independent requests. The precedence and explicit overrides are recorded in DECISIONS_AND_CONFLICTS_EN.md. Pending accounting or operational decisions remain visible gates; avoiding contradictions does not authorize inventing an accountant's decision.

## Architecture baseline

Use .NET 10 LTS, ASP.NET Core, EF Core/Npgsql and PostgreSQL 17, with responsive Flutter Web as the initial desktop/mobile-browser client. This replaces the earlier NestJS/Prisma recommendation without replacing Friend Peanut business rules. Pin supported compatible package versions during S0. The referenced description of .NET 9 as LTS is incorrect, and .NET 8/9 support ended on 10 November 2026. Native Windows/mobile releases require an explicit additional deliverable and client-session design.

Backend layers are Domain, Application, Infrastructure and WebApi. Domain uses the BCL only, with no external NuGet, EF, HTTP or storage dependencies. Application has a project reference to Domain only and owns use cases, approved validation libraries and pure I/O ports under Application/Abstractions. Infrastructure implements the ports and contains persistence, identity, storage and the trusted VPN adapter. WebApi maps HTTP, applies authentication/authorization and composes dependencies. Controllers/endpoints contain no business rules or direct DbContext access.

Flutter presentation depends on domain; data implements domain repository interfaces. Domain uses Dart without Flutter, HTTP or JSON dependencies. Widgets do not call the network or perform authoritative stock/accounting calculations. A BLoC/Cubit calls a use case, which calls a repository interface. DTO parsing and infrastructure clients belong in data. Use typed immutable loading, empty, failure, conflict and success states.

## Clean Code, OOP and SOLID

- Aggregates protect their state through operations such as Submit, Approve and Post rather than unrestricted public setters. Quantity includes value and unit; Money includes amount and the approved currency. Do not add incompatible units or currencies.
- Give each class a clear responsibility, meaningful names, guard clauses and focused methods. Prefer composition when inheritance adds no genuine substitutability. Generic Result and PagedResult can be useful; a universal repository or an interface for every class is not mandatory.
- Use a strategy interface when there are real approved alternatives. An unapproved valuation or allocation strategy must fail with POLICY_PENDING/PolicyNotApproved rather than returning a misleading zero.
- Apply SRP, OCP, LSP, ISP and DIP to actual boundaries. Domain owns invariants, Application coordinates the transaction, and repositories implement I/O. Database constraints are additional integrity barriers, not a substitute for domain rules.
- Use constructor injection and appropriate lifetimes. DbContext and request handlers are scoped. A singleton must be genuinely safe and must never capture a scoped DbContext. Avoid service locators, hidden service creation, global mutable state and unnecessary static helpers. Constructing a value object with new is normal.
- Remove dead code and unexplained magic values. Do not replace clarity with comments explaining avoidable complexity. Avoid God classes/methods, deep nesting, meaningless names and duplicated rules.
- Do not use async void, .Result, .Wait(), GetAwaiter().GetResult() or Thread.Sleep in an I/O chain. Propagate CancellationToken, configure timeouts and dispose resources deterministically with using/await using. Do not mark a method async when it has no asynchronous work.

## Required algorithms

ALGORITHMS_AND_OOP_EN.md defines the authentication, posting, transfer/count/reversal, manufacturing, finance, conversion/search, migration and client-failure algorithms.

The posting sequence is: authorize the current user/resource/channel; validate DTO, precision and policy; start a transaction; reserve/replay idempotency; lock the document and sorted balance keys; verify version/state/availability; calculate signed effects; write the batch, immutable ledger, cache, header, audit and saved response; then commit everything or roll back everything. Finish a replay transaction before returning its saved response. An unknown HTTP outcome is retried with the same key and payload.

Aggregate k input lines in a dictionary, then sort u distinct balance keys: O(k + u log u). Reconciliation aggregates n ledger records in the database rather than loading them into Flutter. Use O(V+E) graph checks where applicable for hierarchy/lineage cycles, together with suitable locks. Do not invent FIFO, weighted-average valuation, output cost allocation or partnership formulas while their policies are unapproved.

## Data and document integrity

documents is the canonical header. Typed document tables share its primary key; the API id is documents.id. Posted headers, posted lines, stock ledger and audit records are protected. A reversal is a new posted document linked through document_reversals. The original remains POSTED and immutable; effectiveStatus is derived as REVERSED.

Use DRAFT -> SUBMITTED -> APPROVED -> POSTED, with reasoned rejection/cancellation before posting. Rejected documents are terminal in this baseline; reopening requires a new workflow decision or a new draft. No arbitrary PATCH on status and no direct balance-edit endpoint.

The balance table is a cache of the ledger. Transfers write both sides atomically. Preserve historical party/item/unit/price snapshots. Foreign keys use RESTRICT for historical integrity; deactivate records instead of deleting their history. Use an application-managed positive bigint version concurrency token and serialize it as text. PostgreSQL does not use SQL Server's rowversion type.

Use numeric(18,3) for quantities, numeric(18,4) for prices, numeric(18,2) for amounts and numeric(18,6) for conversion factors. Decimal values travel as JSON strings. Reject quantities that cannot be represented exactly rather than silently rounding them. Mass items use KG; unresolved packaging units remain blocked. Resolve untracked items to one system lot instead of NULL balance keys.

Require explicit DIRECT or STORED Nesba routing. Intermediate outputs cannot be counted again with the final products that consumed them. Lock recovered source output before allocating reprocessing quantities. A negative-stock exception requires negativeStockOverrideRequested=true, stock.allow_negative, a nonempty reason and audit; permission alone does not request an override.

Read-only EF queries use AsNoTracking, direct DTO projections, scope filters, bounded pagination and deterministic sorting. Commands that modify aggregates may use tracking. Avoid uncontrolled Include chains, implicit lazy loading, N+1 queries and SaveChanges inside loops. Parameterize lock SQL and never concatenate client input. Review each migration, index and rollback plan.

## Authentication and security

The initial client is a same-origin browser. Use an opaque HttpOnly Secure session cookie, a separate pre-authentication challenge cookie and CSRF protection on mutations. Do not put JWTs in localStorage merely because the unrelated example uses JWT. Return API 401/403 responses rather than HTML login redirects.

This baseline selects ASP.NET Identity PasswordHasher with its versioned PBKDF2 format, salts and rehash support in Infrastructure. ADR-019 records the explicit alternative to the older Argon2id recommendation. Do not implement cryptography manually or let developers choose incompatible hashing formats independently.

Implement real MFA enrollment, verification, replay prevention and recovery for sensitive privileges and external access. Do not ship a decorative QR, a fixed connected indicator or success based only on a six-digit input. Provide step-up MFA for the relevant operations. Compare session security stamps against current server state. Account, role, scope and remote-access changes revoke affected sessions.

Separate guest networking from the work LAN. VPN grants reach the HTTPS application only. Device approval, the account's remote-access flag, trusted connection identity, permissions/scopes and MFA are separate checks. Device identity comes from a trusted adapter, not a client-supplied header. Fail closed when identity cannot be verified. Strong restriction to one physical phone may require managed hardware-backed credentials/MDM; a copyable VPN profile alone does not prove physical-device identity.

Enforce authorization on reads, writes, report exports and every resource identifier. Defend against IDOR/BOLA, mass assignment, injection, SSRF, XSS and data disclosure. Keep CORS explicit and TLS certificates trusted on the actual devices. Validate attachment size, MIME/signature, randomized storage key and download access. Never store secrets in Git or logs. Necessary security metadata requires restricted access, data minimization and an approved retention policy.

## API, errors and observability

Follow contracts/SHARED_CONTRACT_EN.md: /api/v1, camelCase, UUIDs, UTC timestamps, business dates, decimal/version strings and uppercase enums. Pagination defaults to 25 and is limited to 100. Problem Details includes code, messageAr and traceId, with field errors where needed.

Use 200/201 for normal responses, 401/403 for identity/access, 409 for state/version/idempotency/policy conflicts and 422 for validation. Classify infrastructure failures separately as appropriate 500/503 responses. Do not invent a different envelope in each module or leak raw exceptions.

Use Serilog JSON, correlation/trace propagation, liveness/readiness and operational monitoring of services, disks and backups. Business audit is append-only and separate from rotating technical logs. Do not log passwords, OTPs, tokens, MFA secrets or full sensitive payloads. Retry only classified transient failures after rollback, using the same idempotency context; never retry a permission denial or pending policy as if it were a network error.

## Feature implementation workflow

Before implementation, write the business problem, behavior, inputs, authorization/resource scope, acceptance criteria, dependencies, boundaries, failures, threats, database impact and performance assumptions. Review the contract with the other discipline. Flutter may use contract-accurate test fixtures, but no mock authentication or fake operational results may enter release builds.

Backend work starts with a typed use case, validator, domain behavior and appropriate tests. A feature with several commands/queries must keep their responsibilities focused rather than becoming a multipurpose handler. Planned paths are starting boundaries, not a requirement to create useless abstractions or empty files.

Test happy paths, invalid/missing/boundary values, authorization, concurrency and dependency failures where relevant. Add meaningful regression coverage for fixed bugs. Validate relational SQL and locking against PostgreSQL rather than assuming EF InMemory represents them. Test Arabic/mobile layouts, connectivity, retry behavior, session revocation and denied actions.

Done means accepted behavior, correct layer boundaries, precision/validation/security, suitable passing tests, self-review and independent peer review, successful CI, updated contracts/diagrams/migrations and integration evidence. Include deployment/rollback documentation where affected. All tests passing does not mean 100 percent coverage. The source target is at least 80 percent coverage for the designated posting/inventory/manufacturing modules, alongside scenario quality.

## Ownership and conflict prevention

Mayar owns OpenAPI and Ayman reviews Flutter compatibility. Yara owns the domain data model; Emad reviews schema/locking and coordinates migration order. Ayman owns Flutter core networking/router/UI, with Shahanda reviewing responsiveness and integration. Change shared files through their recorded owner even when another feature owner contributes the implementation.

Use small feature-linked PRs stating what changed, why, risks, validation, database/security changes and rollout implications. The reviewer must differ from the author. A contract change is reviewed once by both sides and then propagated consistently. Do not let three developers create competing migrations from the same model snapshot. No repository publishing or merging is performed by this package.

AI may assist analysis, implementation and review; engineers remain responsible for understanding each accepted change. Do not copy unrelated business logic or demo values into production. Raise defects, missing requirements and operational risks openly with their impact and resolution options.

## Sprints, operations and unresolved decisions

planning/SPRINT_PLAN_EN.md defines S0-S9 without dates or durations. Independent S6/S7 work may start after S3 once posting and contracts are stable. Cross-domain reports follow their source workflows. Final migration follows rehearsed backup, restoration, reconciliation and rollback.

PITR requires a valid base backup and continuous WAL; pg_dump is an additional backup, not the PITR base. Back up attachments, configuration and required recovery keys as well as the database. Use encrypted, separate, disconnected/off-site copies and test restoration. Approve retention and measure RPO/RTO rather than promising untested recovery times. No existing disk is erased by a design document.

Management/accountant decisions remain pending where appropriate: the three main-user permission matrix, factory operators, opening-balance responsibilities, Bayft meaning, packaging units, Rojekt grades, Factory 2 raw codes, chart of accounts, valuation/allocation, loss treatment, automatic accounting, approval limits, periods, tax/currency and invoice layout. Phone limits/MDM, hardware/router/public-IP details and legacy migration scope also require confirmation. Preserve explicit gates instead of manufacturing decisions.

## Package map

The Backend and Frontend specifications each cover all 128 feature ids. PROJECT_SCOPE_EN.md defines boundaries. ALGORITHMS_AND_OOP_EN.md explains algorithms. database contains schema/integrity/seed/dictionary files. diagrams contains ERD, Class, Use Case, Activity and Sequence source/SVG/PNG files and the detailed use-case catalog. planning contains assignments and acceptance gates. validation distinguishes executed checks from implementation work not yet tested. START_HERE.html is an offline English viewer.
