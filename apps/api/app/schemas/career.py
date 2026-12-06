from datetime import datetime
from uuid import UUID

from pydantic import BaseModel


class SourceDocumentResponse(BaseModel):
    id: UUID
    original_filename: str
    media_type: str
    size_bytes: int
    sha256: str
    status: str
    extracted_text: str | None
    created_at: datetime

    model_config = {"from_attributes": True}
