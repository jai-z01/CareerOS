# CareerOS API

## Base URL

The local API is served at `http://127.0.0.1:8000`. Version 1 endpoints use the
`/api/v1` prefix.

## Health

`GET /api/v1/health`

Returns the API status.

## Career documents

`POST /api/v1/career/documents`

Accepts a multipart upload named `file`. Supported media types are PDF, DOCX,
and TXT. Uploads are limited to 10 MB.

Successful responses contain the document UUID, original filename, media type,
size, SHA-256 digest, processing status, extracted text, and creation timestamp.

`GET /api/v1/career/documents`

Lists source documents for the default personal workspace, newest first.
