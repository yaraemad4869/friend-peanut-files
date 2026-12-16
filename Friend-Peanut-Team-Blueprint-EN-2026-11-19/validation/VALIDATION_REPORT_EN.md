# English Edition Validation Report

Edition: 19 November 2026. This report distinguishes validated design artifacts from an implemented application.

## Results

- **145 English-edition checks passed**: all 128 feature identities, original owner/reviewer assignments, gates, planned paths and technical references are preserved; descriptions and acceptance criteria use the English translation map. Both independent specifications include every feature once. The use-case catalog, 77-table dictionary, 19 decisions and ten logical sprints are complete. Authored working text is English.
- **7 offline-viewer checks passed** in headless Microsoft Edge: English LTR labels, all features/team members, search and English filters, ten sprints, five SVGs and zoom, all 77 tables, local links and all six mobile sections. There were no JavaScript errors or external network requests.
- **Portable consistency validation passed** using Python's standard library: registry/model, owner/reviewer separation, matrix, API references, planned paths, SQL/ERD coverage, portable SVG labels, source hashes and viewer links.
- **33 baseline design checks were inherited** from 18 November, including isolated PostgreSQL SQL/trigger/seed execution and OpenAPI validation. The English edition preserves the four SQL files, OpenAPI and all fifteen diagram assets byte-for-byte. Original reference documents retain their recorded hashes. These are existing baseline results, not a newly performed production deployment test.

The translation changes documentation/display text and Romanizes the five team names. It does not change the 245 HTTP operations, data definitions, fixed account/warehouse limits, assignment ownership, workflow gates or 1,183 planned paths. The actual application remains Arabic RTL, including canonical field names and approved business seed values.

## Inherited baseline evidence

Engine: PGlite isolated PostgreSQL; not a Windows Server integration environment. The following results are recorded in check-results.json with their original date.

- PASS 128 feature ids match backend, frontend, ownership, review and sprint registry
- PASS OpenAPI reference and schema validation — 245 operations
- PASS PostgreSQL schema, triggers and reference seed executed — 77 tables
- PASS Exactly 15 inactive accounts and four warehouses, no seeded passwords or remote access
- PASS Reject account slot 16
- PASS Reject deletion of account slot
- PASS Reject fifth warehouse code
- PASS Reject fourth remote account
- PASS Reject duplicate normalized alias pointing to another item
- PASS Reject unbalanced posted journal
- PASS Accept balanced journal with one canonical document id
- PASS Prevent modification of posted header
- PASS Prevent modification of posted journal lines
- PASS Prevent deletion of posted typed header
- PASS Reject lot belonging to another item
- PASS Reject inexact quantity conversion
- PASS Accept exact 2.5 TON to 2500 KG posting and matching ledger/cache
- PASS Reject repeated posting batch
- PASS Protect append-only ledger
- PASS Reject negative cache without explicit exception
- PASS Reject negative override without a reason
- PASS Protect append-only audit
- PASS Reject transfer to same warehouse
- PASS Accept atomic paired transfer with zero net quantity
- PASS Reject incomplete transfer and roll back all its ledger rows
- PASS Ledger and balance cache reconcile after receipt and transfer
- PASS Reject linking an unposted reversal
- PASS Keep reservations disabled by baseline
- PASS Rendered 01-erd — 19801x5379 SVG
- PASS Rendered 02-class — 2062x1174 SVG
- PASS Rendered 03-use-cases — 1586x1255 SVG
- PASS Rendered 04-activity — 914x3573 SVG
- PASS Rendered 05-sequence — 1258x1703 SVG

## English viewer evidence

- PASS English LTR viewer renders 128 feature cards and five team members
- PASS Feature search and English owner/sprint filters match the shared registry
- PASS All ten logical sprints display without assigned dates or durations
- PASS All five SVG diagrams load with portable labels and working zoom
- PASS All 77 schema table definitions display in the English viewer
- PASS All local document, diagram and editable-source links resolve
- PASS All six mobile sections fit with no JavaScript errors or external requests

Screenshots: viewer-overview-en.png, viewer-feature-en.png, viewer-diagram-en.png and viewer-mobile-en.png. Desktop overview, expanded feature and mobile output were visually inspected. The diagrams retain the already reviewed baseline rendering. The large ERD requires native-size/SVG inspection for individual labels.

## Reproduce portable checks

```text
python validation/validate_blueprint.py
```

This reads local files only and requires no third-party Python package, database or network. portable-check-results.json records the result. english-check-results.json records edition equivalence checks; comparing the original technical assets requires the baseline package. viewer-check-results.json records the local-browser checks.

## Not executed or claimed

No complete .NET/Flutter application build, implemented EF migration deployment, production account provisioning, real concurrent production workload, factory server performance benchmark, physical VPN/router/MDM enrollment, client-data import, real backup recovery, disk modification or production acceptance test was performed by this documentation edition. These remain implementation/release acceptance work. No measured RPO/RTO or server capacity guarantee is implied.

The source snapshot's Dart/Flutter toolchain compatibility issue remains an implementation prerequisite, not a completed build. Proposed notifications, disabled reservations/quality structures and unapproved accounting policies remain explicitly gated. A passing design or translated document is not evidence that a planned feature is Done.
