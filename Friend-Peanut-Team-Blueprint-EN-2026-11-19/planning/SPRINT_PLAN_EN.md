# Sprint Plan — No Dates or Durations

Ten logical delivery gates, S0-S9. There are no agreed dates, weeks, hours or sprint lengths. Assignments below cover all 128 requirements, including explicitly proposed/blocked items. S6 and S7 may proceed after S3 alongside stable manufacturing work when contracts/shared services are frozen. Parallel work does not authorize two owners to edit the same shared path.

| Member | Role | Feature ownership | Shared responsibility |
| --- | --- | --- | --- |
| Ayman | Flutter | 62 | Flutter core/router/network and API compatibility |
| Shahanda | Flutter | 66 | Responsive shared widgets and Flutter integration review |
| Mayar | Backend | 46 | API contract, identity/security and finance |
| Yara | Backend | 43 | Domain data model and business relationships |
| Emad | Backend | 39 | Posting/locks, migration sequence and deployment |

## S0 Contracts and engineering foundation

Goal: Freeze the shared contract, data model, architecture boundaries and development baseline.

Dependencies: None; foundation gate.

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Own Flutter architecture, router and typed session/API contract. |
| Shahanda | Build shared responsive/RTL widgets; review the path migration and architecture tests. |
| Mayar | Own Clean Architecture setup, OpenAPI, authentication states and Problem Details. |
| Yara | Review domain concepts, units, relationships and all 77 modeled tables. |
| Emad | Own SQL/integrity planning, migration sequencing, PostingService design and CI setup. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| UI-01 | Arabic RTL interface | Ayman / Shahanda | Mayar / Yara | NONE |
| UI-02 | Navigation sidebar | Ayman / Shahanda | Mayar / Yara | NONE |
| UI-04 | Consistent section identity | Ayman / Shahanda | Mayar / Yara | NONE |
| UI-09 | Arabic user-facing errors | Ayman / Shahanda | Mayar / Yara | NONE |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S1 Identity, access and master data

Goal: Deliver real authentication, scoped permissions, fixed account slots and approved master data.

Dependencies: S0

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Connect login/MFA/permissions and remove simulated authentication success. |
| Shahanda | Implement item, party, unit and warehouse interfaces. |
| Mayar | Implement sessions, MFA, account lifecycle and policy-based authorization. |
| Yara | Implement master-data use cases, conversions, lots and historical-record protection. |
| Emad | Integrate persistence and review scoped queries, session invalidation and concurrency. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| UI-03 | Home page and five business sections | Ayman / Shahanda | Mayar / Yara | NONE |
| UI-05 | Real connection status | Ayman / Shahanda | Mayar / Yara | NONE |
| UI-08 | Permission-aware actions | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-01 | Login and logout | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-02 | Mandatory first password change | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-03 | Account status management | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-04 | Account lockout and login history | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-05 | TOTP multifactor authentication | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-06 | Session management and revocation | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-07 | Roles and action permissions | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-08 | Warehouse, factory and department scope | Ayman / Shahanda | Mayar / Yara | NONE |
| AUTH-09 | Factory operator assignments | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| AUTH-10 | Individual main-user permissions | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| AUTH-11 | My profile and security settings | Ayman / Shahanda | Mayar / Yara | NONE |
| MD-01 | Item master catalog | Shahanda / Ayman | Yara / Emad | NONE |
| MD-02 | Item category hierarchy | Shahanda / Ayman | Yara / Emad | NONE |
| MD-03 | Alternative item-name search | Shahanda / Ayman | Yara / Emad | NONE |
| MD-04 | Separate similar item identities | Shahanda / Ayman | Yara / Emad | NONE |
| MD-05 | Create approved seed items | Shahanda / Ayman | Yara / Emad | NONE |
| MD-06 | Hold unapproved Rojekt grades | Shahanda / Ayman | Yara / Emad | POLICY_APPROVAL_REQUIRED |
| MD-07 | Deactivate items with history | Shahanda / Ayman | Yara / Emad | NONE |
| MD-08 | Four fixed operating warehouses | Shahanda / Ayman | Yara / Emad | NONE |
| MD-09 | Units and quantity conversion | Shahanda / Ayman | Yara / Emad | NONE |
| MD-10 | Block pending packaging units | Shahanda / Ayman | Yara / Emad | POLICY_APPROVAL_REQUIRED |
| MD-11 | Unified customers and suppliers | Shahanda / Ayman | Yara / Emad | NONE |
| MD-12 | Cost centers | Shahanda / Ayman | Yara / Emad | NONE |
| MD-13 | Lots and batches | Shahanda / Ayman | Yara / Emad | NONE |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S2 Stock ledger and atomic posting

Goal: Deliver transaction safety, ordered locks, exact quantities and idempotent posting.

Dependencies: S1

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Review retries, decimal values, errors and shared-shell integration. |
| Shahanda | Implement stock document, ledger and balance interfaces with conflict handling. |
| Mayar | Review posting contracts, idempotency, auditing and action permissions. |
| Yara | Test lot/unit relationships, integrity failures and relevant boundaries. |
| Emad | Implement ledger/cache transactions, lock order and replay protection. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| INV-01 | Opening stock balances | Shahanda / Ayman | Emad / Mayar | POLICY_APPROVAL_REQUIRED |
| INV-02 | Purchase receipt | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-03 | Harvest receipt | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-04 | Production receipt | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-05 | Production material issue | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-06 | Agricultural input issue | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-07 | Sales stock issue | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-12 | Intermediate-product stock movement | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-14 | Document approval and posting lifecycle | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-15 | Stock availability and negative-stock exception | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-16 | Idempotent posting | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-17 | Current stock balances | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-18 | Item movement ledger | Shahanda / Ayman | Emad / Mayar | NONE |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S3 Inventory lifecycle and trading

Goal: Deliver transfers, counting, returns, reversals and linked purchase/sales stock effects.

Dependencies: S2

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Unify printing, attachments and conflict messages; review workflows. |
| Shahanda | Implement transfer, count, reversal, purchase and sales interfaces. |
| Mayar | Implement trading snapshots and keep unapproved financial integration disabled. |
| Yara | Implement counting, adjustments, returns, reversal and attachment integration. |
| Emad | Review atomic stock effects and opposite-direction transfer scenarios. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| INV-08 | Atomic warehouse transfer | Shahanda / Ayman | Emad / Mayar | NONE |
| INV-09 | Purchase and sales returns | Shahanda / Ayman | Yara / Emad | NONE |
| INV-10 | Physical stock count | Shahanda / Ayman | Yara / Emad | NONE |
| INV-11 | Stock adjustments | Shahanda / Ayman | Yara / Emad | NONE |
| INV-13 | Reverse posted stock documents | Shahanda / Ayman | Yara / Emad | NONE |
| INV-19 | Document printing | Shahanda / Ayman | Yara / Emad | NONE |
| INV-20 | Document attachments | Shahanda / Ayman | Yara / Emad | NONE |
| PS-01 | Purchase documents | Shahanda / Ayman | Mayar / Yara | NONE |
| PS-02 | Sales documents | Shahanda / Ayman | Mayar / Yara | NONE |
| PS-03 | Historical party snapshots | Shahanda / Ayman | Mayar / Yara | NONE |
| PS-04 | Hold automatic receivable/payable integration | Shahanda / Ayman | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| PS-05 | Invoice template approval | Shahanda / Ayman | Mayar / Yara | POLICY_APPROVAL_REQUIRED |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S4 Factory 1 sorting

Goal: Deliver raw input, multiple outputs, loss tracking and material reconciliation.

Dependencies: S3

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Implement Factory 1 inputs, outputs, losses and reconciliation interfaces. |
| Shahanda | Review responsiveness and shared production widgets; prepare Factory 2 components. |
| Mayar | Review manufacturing permissions, contract boundaries and audit integration. |
| Yara | Implement Factory 1 domain/use cases and recorded costs without assumed allocation. |
| Emad | Integrate manufacturing posting with stock and test multi-output atomicity. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| F1-01 | Create a sorting production order | Ayman / Shahanda | Yara / Emad | NONE |
| F1-02 | Sorting raw-material inputs | Ayman / Shahanda | Yara / Emad | NONE |
| F1-03 | Multiple sorting outputs | Ayman / Shahanda | Yara / Emad | NONE |
| F1-04 | Sorting material reconciliation | Ayman / Shahanda | Yara / Emad | NONE |
| F1-05 | Sorting loss tracking | Ayman / Shahanda | Yara / Emad | NONE |
| F1-06 | Recorded sorting costs | Ayman / Shahanda | Yara / Emad | POLICY_APPROVAL_REQUIRED |
| F1-07 | Atomic sorting production posting | Ayman / Shahanda | Yara / Emad | NONE |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S5 Factory 2 peeling

Goal: Deliver stages, explicit Nesba paths, recovered material and reprocessing lineage.

Dependencies: S4

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Review production navigation, errors and network-failure behavior. |
| Shahanda | Implement oven/peeling stages, explicit Nesba paths and production-chain views. |
| Mayar | Review authorization, version handling and reversal dependencies. |
| Yara | Review lot/source-output lineage and graph-cycle prevention. |
| Emad | Implement Factory 2 posting, intermediate paths and locked recovered-quantity allocation. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| F2-01 | Select the exact peeling raw-item code | Shahanda / Ayman | Emad / Mayar | POLICY_APPROVAL_REQUIRED |
| F2-02 | Oven stage | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-03 | Peeling machine stage | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-04 | Direct Nesba routing | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-05 | Stored Nesba routing | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-06 | Explicit Nesba path selection | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-07 | Second sorting | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-08 | Recovered-product reprocessing | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-09 | Prevent intermediate double counting | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-10 | Production and reprocessing chain | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-11 | Stage and order reconciliation | Shahanda / Ayman | Emad / Mayar | NONE |
| F2-12 | Recorded peeling and reprocessing costs | Shahanda / Ayman | Emad / Mayar | POLICY_APPROVAL_REQUIRED |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S6 Agriculture and operating resources

Goal: Deliver seasons, work units, stages, equipment, trips and harvest integration.

Dependencies: S3

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Implement season, work-unit, stage, equipment, trip and harvest interfaces. |
| Shahanda | Review mobile behavior and prepare shared finance/cash fields. |
| Mayar | Review agricultural cash integration and prevention of duplicate expenses. |
| Yara | Implement agricultural use cases and stage/harvest relationships. |
| Emad | Review equipment/transport integration, ledger effects and reconciliation. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| AGR-01 | Agricultural warehouse operations | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-02 | Agricultural seasons | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-03 | Work units called Bayft | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-04 | Flexible work-unit stages | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-05 | Stage inputs | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-06 | Equipment register | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-07 | Equipment usage | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-08 | Agricultural cash account | Ayman / Shahanda | Yara / Emad | POLICY_APPROVAL_REQUIRED |
| AGR-09 | Transport vehicles and trips | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-10 | Harvest receiving | Ayman / Shahanda | Yara / Emad | NONE |
| AGR-11 | Recorded agricultural costs | Ayman / Shahanda | Yara / Emad | POLICY_APPROVAL_REQUIRED |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S7 Approved finance workflows

Goal: Deliver manual accounting, cash, expenses and locked open-item settlements.

Dependencies: S3

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Implement journal, cash, expense, settlement and pending-policy interfaces. |
| Shahanda | Review finance/trading integration, printing and unbalanced-entry errors. |
| Mayar | Implement approved manual finance, reversals and locked settlements. |
| Yara | Review account hierarchies, scope and exact-value rules. |
| Emad | Test settlement concurrency, migration integration and reconciliation. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| FIN-01 | Cash and bank accounts | Ayman / Shahanda | Mayar / Yara | NONE |
| FIN-02 | Party financial statements | Ayman / Shahanda | Mayar / Yara | NONE |
| FIN-03 | Expenses and payables | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| FIN-04 | Activity cost summaries | Ayman / Shahanda | Mayar / Yara | NONE |
| FIN-05 | Chart of accounts | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| FIN-06 | Manual journal entries | Ayman / Shahanda | Mayar / Yara | NONE |
| FIN-07 | Journal reversal | Ayman / Shahanda | Mayar / Yara | NONE |
| FIN-08 | Open-item settlement | Ayman / Shahanda | Mayar / Yara | NONE |
| FIN-09 | Hold automatic accounting | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S8 Reports, administration and operations

Goal: Complete scoped reports, settings/audit, trusted VPN deployment, monitoring and backup/restore work.

Dependencies: S4, S5, S6, S7

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Implement finance/executive reports, administration, settings and dashboards. |
| Shahanda | Implement operational reports/export and review LAN/mobile UX. |
| Mayar | Implement assigned reports, security, settings and audit; review the final API contract. |
| Yara | Implement assigned domain reports and verify scope, values and schema consistency. |
| Emad | Implement assigned reports, trusted VPN/Windows deployment, monitoring and backup/restore procedures. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| UI-06 | Search and filters | Ayman / Shahanda | Mayar / Yara | NONE |
| UI-07 | Printing and report export | Ayman / Shahanda | Mayar / Yara | NONE |
| REP-01 | Warehouse balance report | Shahanda / Ayman | Emad / Mayar | NONE |
| REP-02 | Item movement report | Shahanda / Ayman | Mayar / Yara | NONE |
| REP-03 | Receipts and issues report | Shahanda / Ayman | Yara / Emad | NONE |
| REP-04 | Warehouse transfer report | Shahanda / Ayman | Emad / Mayar | NONE |
| REP-05 | Stock-count differences report | Shahanda / Ayman | Mayar / Yara | NONE |
| REP-06 | Factory 1 production report | Shahanda / Ayman | Yara / Emad | NONE |
| REP-07 | Factory 2 production report | Shahanda / Ayman | Emad / Mayar | NONE |
| REP-08 | Production loss report | Shahanda / Ayman | Mayar / Yara | NONE |
| REP-09 | Nesba and recovered-product report | Shahanda / Ayman | Yara / Emad | NONE |
| REP-10 | Recorded production cost report | Shahanda / Ayman | Emad / Mayar | NONE |
| REP-11 | Agricultural cost report | Ayman / Shahanda | Mayar / Yara | NONE |
| REP-12 | Work-unit report | Ayman / Shahanda | Yara / Emad | NONE |
| REP-13 | Equipment usage report | Ayman / Shahanda | Emad / Mayar | NONE |
| REP-14 | Transport trip report | Ayman / Shahanda | Mayar / Yara | NONE |
| REP-15 | Customer and supplier activity report | Ayman / Shahanda | Yara / Emad | NONE |
| REP-16 | Purchase and sales report | Ayman / Shahanda | Emad / Mayar | NONE |
| REP-17 | Finance and expense report | Ayman / Shahanda | Mayar / Yara | NONE |
| REP-18 | Executive operational reports | Ayman / Shahanda | Yara / Emad | NONE |
| REP-19 | Dashboard KPIs | Ayman / Shahanda | Emad / Mayar | NONE |
| REP-20 | Report printing and export | Ayman / Shahanda | Mayar / Yara | NONE |
| SYS-01 | Proposed approval notifications | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| SYS-02 | Proposed stock alerts | Ayman / Shahanda | Mayar / Yara | POLICY_APPROVAL_REQUIRED |
| SYS-03 | Approved system settings | Ayman / Shahanda | Mayar / Yara | NONE |
| SYS-04 | Document numbering | Ayman / Shahanda | Mayar / Yara | NONE |
| SYS-05 | Protected audit history | Ayman / Shahanda | Mayar / Yara | NONE |
| OPS-01 | On-premises deployment | Shahanda / Ayman | Emad / Mayar | NONE |
| OPS-02 | Private remote access | Shahanda / Ayman | Emad / Mayar | NONE |
| OPS-03 | Encrypted automatic backups | Shahanda / Ayman | Emad / Mayar | POLICY_APPROVAL_REQUIRED |
| OPS-04 | Tested restoration | Shahanda / Ayman | Emad / Mayar | NONE |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.


## S9 Migration, acceptance and handover

Goal: Rehearse legacy migration, reconcile results, perform UAT, train users and hand over rollback/runbooks.

Dependencies: S8

Individual supporting work:

| Member | Task |
| --- | --- |
| Ayman | Run end-to-end UAT, user training and critical interface fixes. |
| Shahanda | Run mobile/printing/connectivity UAT and assemble the user guide. |
| Mayar | Run API security regression and review secure operational handover. |
| Yara | Reconcile legacy imports, balances and approved business decisions. |
| Emad | Rehearse import/restore/rollback and inspect disks without destructive changes. |

Assigned feature delivery:

| Feature | Requirement | Flutter owner / reviewer | Backend owner / reviewer | Decision gate |
| --- | --- | --- | --- | --- |
| OPS-05 | Legacy data migration | Shahanda / Ayman | Emad / Mayar | NONE |
| OPS-06 | Protect existing disks | Shahanda / Ayman | Emad / Mayar | NONE |

Exit gate: demonstrate the assigned acceptance criteria with the paired side, pass relevant checks/CI and peer review, update contracts/schema/diagrams/runbooks where affected, and record remaining policy blockers without claiming blocked behavior complete. Never approve a shared-file change without its manifest owner and the relevant reviewer.
