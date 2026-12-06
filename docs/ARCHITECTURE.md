# CareerOS Architecture

## Architecture style

CareerOS uses a modular monolith. The Next.js frontend and FastAPI backend are independently organized and run as separate processes, while backend modules share one deployable application and PostgreSQL database.

Microservices are not used in v1.

## Component responsibilities

### Frontend

The Next.js application provides dashboards, forms, tables, career verification, opportunity analysis, resume editing, application Kanban views, and agent activity.

TanStack Query manages server state and React Hook Form with Zod manages form state and validation. Frontend API contracts must originate from backend OpenAPI definitions when generation is introduced.

### Backend

FastAPI exposes versioned REST APIs. Backend directories separate:

- API routes
- Pydantic schemas
- SQLAlchemy models
- repositories
- services
- workflows
- document processing
- external integrations

Business logic belongs in services. Agent workflows orchestrate services and tools; they do not bypass authorization or directly manipulate database tables.

### Database

PostgreSQL stores relational application data and pgvector embeddings. PostgreSQL full-text search and pgvector provide hybrid retrieval. A separate vector database is unnecessary for v1.

SQLAlchemy is the ORM and Alembic manages migrations.

### File storage

The MVP stores source documents and generated artifacts outside database rows. The initial implementation uses local persistent storage behind a repository abstraction so object storage can be added later.

### Agent workflows

LangGraph provides resumable stateful workflows for profile intelligence, opportunity intelligence, application preparation, and later outreach. LangGraph checkpoints are persistent application state, not a substitute for durable domain records.

Redis and Celery are deferred until a genuine asynchronous workload exists.

### AI provider

The application uses one configurable external LLM provider initially. Provider selection and model configuration are centralized. Pydantic validates structured model output. An LLM is never used for ordinary CRUD operations or authoritative job matching.

### MCP

MCP tools are introduced only after their underlying business services work. Tools expose narrowly scoped, authorized capabilities. Ordinary internal application logic uses normal Python service calls.

## Core data flows

### Career document flow

1. Frontend uploads a document to FastAPI.
2. FastAPI validates it and stores the source file.
3. A parsing service extracts text.
4. Structured extraction creates reviewable career records and evidence.
5. The user verifies or rejects records.
6. Approved records become eligible for retrieval.

### Opportunity flow

1. FastAPI ingests pasted text, a URL, or an uploaded document.
2. Deterministic parsing and validated LLM extraction create a versioned opportunity.
3. Company research and requirement analysis are persisted as findings and sources.
4. A matching service combines evidence retrieval with explainable requirement mapping.

### Resume flow

1. The application retrieves approved and relevant career evidence.
2. A service proposes role-specific resume content.
3. Unsupported claims remain suggestions or are rejected.
4. The user reviews and approves content.
5. The document engine generates an immutable resume version.

## Security boundaries

- Authenticate users and apply workspace ownership to all data access.
- Validate file size, extension, and MIME type.
- Store secrets outside source control.
- Treat uploaded and fetched content as untrusted.
- Prevent external content from changing instructions or authorization.
- Limit agent execution and external tool calls.
- Record consequential actions in auditable domain events.

## Current Career Intelligence foundation

Career document uploads enter through FastAPI and are stored outside the
relational database in a configured local directory. A source document row
preserves workspace ownership, file metadata, content digest, processing status,
and extracted text. PDF, DOCX, and TXT parsing is isolated behind a document
extraction service so future OCR or structured extraction can replace or extend
it without changing API contracts.

## Deployment

Docker Compose runs PostgreSQL, pgvector, FastAPI, and Next.js locally. Cloud deployment can later move Next.js to Vercel, FastAPI and workers to persistent containers, PostgreSQL to a managed pgvector-compatible service, and files to object storage.

