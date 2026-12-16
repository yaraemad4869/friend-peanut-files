# Five Diagram Types

1. **ERD** — all 77 schema tables and FK relationships. The diagram displays keys and selected central fields. DATA_DICTIONARY_EN.md lists all fields; SQL defines all constraints/triggers.
2. **Class** — conceptual domain aggregates, value objects, ports and dependency directions; not every technical table or DTO.
3. **Use cases** — actors, operation groups and included authorization. USE_CASE_CATALOG_EN.md details all 128. Mermaid flowchart notation represents use-case semantics rather than strict UML ellipse notation.
4. **Activity** — posting authorization, validation, idempotency, locks, commit/failure and retry behavior.
5. **Sequence** — Flutter, ASP.NET, Application, Domain and PostgreSQL collaboration, including failure outcomes.

Editable .mmd sources, scalable SVG and PNG previews are supplied. START_HERE.html displays them locally and supports zoom/native-size viewing. The full ERD is large: open the SVG or use native size to read individual tables. English labels match schema/component identifiers. These already-English technical assets are byte-identical to the validated baseline. On future schema/FK changes, update the common model and regenerate SQL, ERD and dictionary together.
