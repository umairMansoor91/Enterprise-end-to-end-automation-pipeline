# Implementation Roadmap (Tracked)

## Milestones

| Step | Scope | Status | Notes |
|---|---|---|---|
| 1 | Roadmap and execution tracking | ✅ Done | Tracking document established and used for incremental delivery. |
| 2 | Expand data model for required tables | ✅ Done | Core SQLAlchemy entities now include required domain tables. |
| 3 | Initial Alembic migration | 🚧 In Progress | Extending migration to include all required tables and dependencies. |
| 4 | Repository + service layer wiring | 🚧 In Progress | Lead/workflow read+create paths wired; update/delete pending. |
| 5 | Validation + CI tightening | 🚧 In Progress | Adding tests and removing soft-fail type checks. |

## Active Sprint Backlog
- Complete migration coverage for remaining entities.
- Add API smoke tests for `/health`, `/chat`, `/leads`, `/workflows`.
- Enforce strict CI behavior for mypy.

## Update Log
- 2026-05-11: Roadmap initialized and first implementation slice started.
- 2026-05-11: Continued implementation with migration completion + CI hardening.
