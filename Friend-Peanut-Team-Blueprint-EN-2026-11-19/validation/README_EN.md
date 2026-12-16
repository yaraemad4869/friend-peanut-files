# Validation and Limits

Run `python validation/validate_blueprint.py` from any directory with Python 3. The script uses only the standard library, reads package files and connects to neither a database nor the network. It checks feature/model agreement, ownership/review separation, API references, sprint matrices, planned paths, schema/ERD coverage, portable SVG labels, original source hashes and viewer links.

check-results.json records 33 checks from the 18 November baseline, including PGlite isolated PostgreSQL schema/seed/trigger execution and OpenAPI validation. The English edition preserves those SQL/OpenAPI/diagram assets byte-for-byte. These are inherited baseline results, not a new Windows Server or physical VPN test. English equivalence, portable consistency and viewer checks are recorded separately.

See VALIDATION_REPORT_EN.md for actual checks and untested implementation/deployment work. A passing design pack is not a working .NET/Flutter application, completed EF migration, production performance benchmark, configured VPN or successful real backup restoration.
