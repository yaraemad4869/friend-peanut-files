# Planned File Structure and Ownership

BACKEND_FILE_STRUCTURE.txt, FRONTEND_FILE_STRUCTURE.txt and PROJECT_FILE_STRUCTURE.txt show the planned source tree. FILE_MANIFEST.csv lists 1,183 distinct paths, an owner, logical sprint, kind, implementation status and feature references. The file trees are English and unchanged from the unified baseline. A PLANNED path is not an implemented or empty generated application file.

Use one active implementation per feature. A feature owner implements its listed paths; changes to shared paths require the recorded shared-file owner and peer review. Mayar owns the common API contract and Ayman reviews compatibility. Yara owns the domain model and Emad reviews schema/locking. Emad sequences EF migrations to prevent parallel snapshot conflicts. Ayman owns Flutter core/router/network and Shahanda reviews integration and responsive behavior.

Do not create three divergent copies of a DTO, permission policy, repository interface, posting rule or financial formula. Change the common contract/model first, coordinate the affected Backend/Flutter work and regenerate its outputs. A separate branch per feature and small feature-linked review reduce conflicts; files still need explicit ownership coordination.

Operational frontend/docs paths are user/operator handover documents, not requests to build a database backup or VPN setup screen. Existing Flutter lib/feature paths move to the proposed frontend/lib/features through an explicit import/test refactor; do not keep competing implementations.
