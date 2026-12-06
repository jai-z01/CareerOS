# CareerOS Database

## Foundation models

### workspaces

`workspaces` contains workspace ownership boundaries. Each workspace is identified
by a UUID and owns source documents and future career records.

### source_documents

`source_documents` stores metadata and extracted text for uploaded career files.
The binary file is stored outside the database through a storage path.

Key fields include:

- UUID primary key
- workspace foreign key with cascade deletion
- original and stored filenames
- media type and byte size
- SHA-256 content digest
- extracted text
- processing status
- timezone-aware creation timestamp

The first implementation uses the personal workspace UUID
`00000000-0000-0000-0000-000000000001`. Authentication and user ownership are
introduced before workspace-controlled access is considered complete.
