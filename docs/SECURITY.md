# CareerOS Security

## Current safeguards

- Uploaded content is limited to PDF, DOCX, and TXT media types.
- Upload size is limited to 10 MB.
- Uploaded files receive generated stored filenames.
- Source content is separated from extracted text and database ownership records.
- Source document access is grouped under a workspace identifier.
- Uploaded files and pasted text are treated as untrusted content.
- Secrets are kept outside source control.

## Deferred safeguards

Authentication, role-based authorization, explicit workspace membership, virus
scanning, encrypted storage, data export, deletion workflows, audit logging,
and organizational access controls must be added before shared or hosted use.
