import hashlib
from pathlib import Path
from uuid import UUID, uuid4

import pymupdf
from docx.opc.exceptions import PackageNotFoundError
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.source_document import SourceDocument
from app.models.workspace import Workspace
from app.services.document_extraction import extract_text

DEFAULT_WORKSPACE_ID = UUID("00000000-0000-0000-0000-000000000001")
ALLOWED_MEDIA_TYPES = {
    "application/pdf",
    "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    "text/plain",
}


def ensure_default_workspace(db: Session) -> Workspace:
    workspace = db.get(Workspace, DEFAULT_WORKSPACE_ID)
    if workspace is None:
        workspace = Workspace(id=DEFAULT_WORKSPACE_ID, name="Personal workspace")
        db.add(workspace)
        db.commit()
        db.refresh(workspace)
    return workspace


def store_source_document(
    db: Session,
    original_filename: str,
    media_type: str,
    content: bytes,
) -> SourceDocument:
    if media_type not in ALLOWED_MEDIA_TYPES:
        raise ValueError("Unsupported document type")
    if len(content) > settings.max_upload_bytes:
        raise ValueError("Document exceeds the 10 MB upload limit")
    if not content:
        raise ValueError("Document is empty")

    workspace = ensure_default_workspace(db)
    digest = hashlib.sha256(content).hexdigest()
    extension = Path(original_filename).suffix.lower()
    stored_filename = f"{uuid4().hex}{extension}"
    storage_dir = settings.document_storage_path
    storage_dir.mkdir(parents=True, exist_ok=True)
    (storage_dir / stored_filename).write_bytes(content)

    try:
        extracted_text = extract_text(media_type, content)
    except (
        UnicodeDecodeError,
        ValueError,
        pymupdf.FileDataError,
        PackageNotFoundError,
    ):
        extracted_text = None
        status = "extraction_failed"
    else:
        status = "uploaded"

    document = SourceDocument(
        workspace_id=workspace.id,
        original_filename=original_filename[:255],
        stored_filename=stored_filename,
        media_type=media_type,
        size_bytes=len(content),
        sha256=digest,
        extracted_text=extracted_text,
        status=status,
    )
    db.add(document)
    db.commit()
    db.refresh(document)
    return document


def list_source_documents(db: Session) -> list[SourceDocument]:
    statement = (
        select(SourceDocument)
        .where(SourceDocument.workspace_id == DEFAULT_WORKSPACE_ID)
        .order_by(SourceDocument.created_at.desc())
    )
    return list(db.scalars(statement))
