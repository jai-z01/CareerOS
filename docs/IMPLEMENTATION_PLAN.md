# CareerOS Implementation Plan

## Working model

Implement one independently testable milestone at a time. Commit working milestones to Git rather than waiting for the complete application.

Git operations are intentionally left to the user.

## Phase 0: Project foundation

### Milestone 0A: Repository and documentation

- Add `.github/copilot-instructions.md`.
- Add the PRD, architecture, implementation plan, README, environment template, and `.gitignore`.
- Verify the repository structure.

### Milestone 0B: Backend skeleton

- Create the FastAPI application with `uv`.
- Add health and root configuration endpoints.
- Add Pydantic settings.
- Add pytest and Ruff configuration.
- Run the first test and health check.

### Milestone 0C: Frontend skeleton

- Create the Next.js application with TypeScript and Tailwind CSS.
- Add the initial dashboard shell.
- Configure TanStack Query if needed for the API integration milestone.
- Run a production build.

### Milestone 0D: Database foundation

- Start PostgreSQL and pgvector using Docker Compose.
- Add SQLAlchemy and Alembic.
- Create the first migration for identity/workspace foundations or a health marker.
- Verify migrations and database connectivity.

### Milestone 0E: Frontend-backend integration

- Add the backend health endpoint call to the dashboard.
- Generate or establish a typed API contract.
- Verify local communication end to end.

## Subsequent phases

1. Career Intelligence
2. Opportunity Intelligence
3. Application Studio
4. Application Management
5. Outreach
6. Evaluation and hardening

## Current progress

Phase 0 is complete: repository, FastAPI, Next.js, Docker, PostgreSQL, pgvector,
SQLAlchemy, Alembic, and frontend/backend health integration are implemented.

Career Intelligence milestone 1A is complete: workspace-scoped source document
storage, PDF/DOCX/TXT text extraction, upload validation, document listing,
backend tests, and a dashboard upload interface are implemented.

Next milestone: structured career record extraction and verification. This must
remain evidence-backed and must not convert suggestions into verified facts.

## Verification expectations

Each milestone must include:

- What was built
- Technologies and why they are used
- How components communicate
- Important files
- Exact run commands
- Exact test commands
- The main engineering concept learned
- The next milestone

