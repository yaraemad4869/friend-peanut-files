# Friend Peanut Project Scope

English working edition of the unified .NET/Flutter design. There are 128 reference requirements in 12 modules. A feature count is not a screen count, endpoint count or effort estimate. Proposed and decision-dependent requirements are explicitly distinguished. The sprint sequence contains no dates or durations.

## Operating model

Host the application on the factory's internal Core i7 11th-generation/32 GB server. Fifteen computers connect through the LAN. Only three authorized people may connect externally from approved phones through a private VPN. Start with responsive Flutter Web, ASP.NET Core .NET 10 LTS, EF Core/Npgsql and PostgreSQL 17. Expose neither the database nor RDP publicly. The administrator manages accounts, access and logs, while posted history and protected audit records remain immutable through the application.

Use one server and one authoritative database. LAN clients use trusted HTTPS and never connect directly to PostgreSQL. Serve all required web assets locally. An internet outage must not stop local workflows when the LAN, server and local dependencies work. External access requires the factory server and a working internet path. Backup disks are not an automatic standby server; validate capacity, disk health, UPS and recovery needs before rollout.

## Included deliverables

Arabic RTL and responsive screens; navigation/search/printing/export and real connection status; authentication, sessions, MFA, roles and resource scopes; items, units, parties, warehouses and lots; the inventory document lifecycle; sorting and peeling factories with explicit Nesba paths and recovered-product reprocessing; agriculture, work units, stages, equipment, transport, harvest and shared agricultural cash; approved manual finance, journals, expenses, cash and settlements; purchasing/sales; reports, settings and protected audit; on-premises installation, restricted VPN, backup/restore, rehearsed legacy migration, training and operational handover.

Implementation deliverables include source code, reviewed EF migrations and approved seed/configuration, the shared API contract, diagrams/data dictionary, relevant unit/integration/security/concurrency/performance tests, staging/UAT evidence, install/update/rollback runbooks, a tested recovery procedure and acceptance records. This package specifies those deliverables; it does not claim they have already been implemented.

## Decision-dependent or disabled behavior

Automatic accounting, inventory valuation, output cost allocation, loss-accounting treatment, taxes/currency, invoice layout and approval limits require the responsible business/accounting decisions. Do not show final profit or unit cost based on an unapproved method. SYS-01 and SYS-02 notifications are proposals and remain unapproved/disabled. Reservation and production-quality tables are disabled future structures, not additional approved operating features.

The pending-decision register includes the three main users' exact permissions, factory operator roles, opening-balance preparer/approver, the final Bayft definition, packaging units and approved grades/raw codes, accounting policies, exact phone limits, router/Public IP/CGNAT conditions, backup capacity/retention and the legacy import map. Keep independent work moving while blocking only the affected behavior.

## Excluded unless separately approved

A public portal or contracting system; a 50/50 partnership engine; public database hosting; independent offline databases on each computer with later synchronization; operation during server failure without a separately provided replacement; native applications for every platform; weighbridge/machine/biometric integration; paid WhatsApp/SMS; tax/e-invoicing integration; AI features; hardware/licenses and unagreed support commitments. Additions require an explicit reviewed scope change.

## Network and external access

Use managed LAN switching, a reserved server address, local DNS, trusted certificates and a firewall allowing client HTTPS while restricting database administration. Separate guest Wi-Fi. Use an approved VPN route to the application only; do not forward the application or PostgreSQL directly from the router to the public internet.

Because Public IP availability is unknown, evaluate Tailscale with current organizational licensing/device policies and a trusted identity adapter first. It can avoid requiring an inbound port in many network conditions. Direct WireGuard is an alternative after confirming a reachable public endpoint and router configuration. This is a deployment selection gate rather than a promise that either product is already installed. Neither a copyable VPN profile nor a browser device-id header proves a particular physical phone. If the client requires that guarantee, approve an MDM/hardware-backed certificate design and supported devices. Account authorization, approved devices, connection identity, permission/scope and MFA remain separate controls.

## Modules and traceability

| Module | Features | Prefix |
| --- | --- | --- |
| Platform and user experience | 9 | UI |
| Identity, users and access | 11 | AUTH |
| Master data | 13 | MD |
| Inventory and document lifecycle | 20 | INV |
| Factory 1 sorting | 7 | F1 |
| Factory 2 peeling | 12 | F2 |
| Agriculture, equipment and transport | 11 | AGR |
| Finance | 9 | FIN |
| Purchases and sales | 5 | PS |
| Reports and analytics | 20 | REP |
| Settings, notifications and audit | 5 | SYS |
| Deployment and operations | 6 | OPS |

Each requirement has UC-<feature> and AT-<feature> identifiers, two owners, two different reviewers, a sprint, contract references and planned paths in the shared registry. All current implementation states are PLANNED.
