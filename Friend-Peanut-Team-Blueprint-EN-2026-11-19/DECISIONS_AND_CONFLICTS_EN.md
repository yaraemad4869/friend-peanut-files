# Engineering Decisions and Reference Conflicts

The current project request and LAN/VPN/team constraints take precedence. This unified design then resolves technical choices. Original Friend Peanut documents supply domain requirements; the senior .NET specification supplies presentation/engineering style for a different business; the English quality standard applies within this scope. Embedded example prompts in references are not separate instructions.

## ADR-001 Replace NestJS/Prisma with .NET 10 and EF Core/Npgsql

The latest request selects a .NET Backend. Preserve Friend Peanut business rules instead of copying contracting behavior.

## ADR-002 Domain, Application, Infrastructure and WebApi

Domain has no external NuGet dependencies. Put I/O ports in Application; do not duplicate one interface across Domain and Application.

## ADR-003 Cookie sessions for the initial web client

Use same-origin opaque browser sessions, auth_sessions, CSRF and revocation. The unrelated example uses JWT; native-client authentication is a separate deliverable.

## ADR-004 Problem Details, camelCase and pageSize <= 100

Use code/messageAr/traceId rather than message_ar and the older response envelope. Default page size is 25; 100 satisfies the current standard and stays below the older limit of 200.

## ADR-005 Numeric precision follows business meaning

Quantity is 18,3; price 18,4; money 18,2; conversion 18,6. Do not apply a generic 18,4 example to every financial amount.

## ADR-006 bigint version instead of SQL Server rowversion

Use an application-incremented EF concurrency token and JSON string encoding. PostgreSQL does not use the SQL Server rowversion type.

## ADR-007 One canonical document header and shared keys

documents.id is both the API identifier and typed-header identifier. Opening balances are stock movements. Agricultural cash references the same finance account.

## ADR-008 Reversal preserves the posted original

Create a new posted reversing document and a document_reversals link. Keep the original POSTED and immutable; derive effectiveStatus=REVERSED.

## ADR-009 No NULL lot balance keys

Use one system lot for an untracked item and composite lot/item integrity. This avoids duplicate logical balances and assigning a lot to the wrong item.

## ADR-010 Explicit dimensional base units

KG is the base for mass. COUNT/VOLUME/LENGTH support is structural; unresolved packaging stays PENDING. Never infer a bag-to-KG weight.

## ADR-011 AsNoTracking applies to read-only queries

Commands modifying aggregates may use tracking. Scope filters, projections and pagination are required for reads; do not break a write path by applying a read-only rule indiscriminately.

## ADR-012 Business idempotency and safe authentication alternatives

Reserve and save business outcomes in the same transaction. Authentication challenges, TOTP anti-replay and version/CSRF controls protect authentication/reset flows without caching secret request/response data.

## ADR-013 Restrict historical deletes

Friend Peanut historical-integrity requirements override the contracting example of cascading deletion. Foreign keys restrict deletion; deactivate master records.

## ADR-014 Pending policies remain pending

Expose the pending state and return POLICY_PENDING/FEATURE_DISABLED for blocked behavior. A financial strategy returning a fabricated zero is not an approved implementation.

## ADR-015 Phone approval and user authorization are distinct

Require account remote access, an approved device, trusted connection identity, action/scope permission and MFA. A main user is not automatically a VPN administrator. Physical-phone binding may require MDM and protected credentials.

## ADR-016 Sprints have no schedule commitments

S0-S9 define dependency and acceptance order. Do not invent weeks, hours, delivery dates or costs.

## ADR-017 Apply quality requirements within their intended boundary

All executed tests passing is not 100 percent coverage. Never log passwords/OTP/secrets. Minimize and restrict necessary security metadata and apply approved retention.

## ADR-018 Schema and diagrams share one model

Generate SQL, ERD relationships and the data dictionary from the same table model. The class diagram is a conceptual domain view, not every technical table or DTO.

## ADR-019 Select one .NET password hasher

Use ASP.NET Identity PasswordHasher with its versioned PBKDF2 format, salts and rehash support. This explicitly replaces the older Argon2id suggestion. No production password conversion is performed by this design package.

## Business decisions still required

Confirm main-user permissions, factory operators, opening-balance responsibilities, the final Bayft meaning, packaging/grade/raw-code definitions, accountant policies, phone limits, router/public IP, capacities, backup retention and legacy migration. The originals refer to Master Specification v1.1, which was not supplied. Obtain it or have the responsible stakeholders accept this unified scope before resolving business discrepancies. Do not turn a pending policy into a developer assumption.
