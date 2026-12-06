from fastapi import APIRouter, Depends, File, HTTPException, UploadFile, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.career import SourceDocumentResponse
from app.services.career_documents import (
    list_source_documents,
    store_source_document,
)

router = APIRouter(prefix="/career", tags=["career"])


@router.post(
    "/documents",
    response_model=SourceDocumentResponse,
    status_code=status.HTTP_201_CREATED,
)
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
) -> SourceDocumentResponse:
    content = await file.read()
    try:
        document = store_source_document(
            db=db,
            original_filename=file.filename or "document",
            media_type=file.content_type or "application/octet-stream",
            content=content,
        )
    except ValueError as exc:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(exc),
        ) from exc
    return SourceDocumentResponse.model_validate(document)


@router.get("/documents", response_model=list[SourceDocumentResponse])
def get_documents(db: Session = Depends(get_db)) -> list[SourceDocumentResponse]:
    documents = list_source_documents(db)
    return [SourceDocumentResponse.model_validate(document) for document in documents]
