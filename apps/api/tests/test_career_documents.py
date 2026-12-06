from pathlib import Path

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.core.config import settings
from app.core.database import Base, get_db
from app.main import app


def test_upload_txt_document(tmp_path: Path) -> None:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    settings.document_storage_path = tmp_path

    def override_get_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)

    try:
        response = client.post(
            "/api/v1/career/documents",
            files={"file": ("resume.txt", b"Jane Doe\nPython Developer", "text/plain")},
        )

        assert response.status_code == 201
        body = response.json()
        assert body["original_filename"] == "resume.txt"
        assert body["media_type"] == "text/plain"
        assert body["extracted_text"] == "Jane Doe\nPython Developer"
        assert body["status"] == "uploaded"
    finally:
        app.dependency_overrides.clear()


def test_rejects_unsupported_document(tmp_path: Path) -> None:
    engine = create_engine(
        "sqlite://",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    Base.metadata.create_all(engine)
    settings.document_storage_path = tmp_path

    def override_get_db():
        with Session(engine) as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    client = TestClient(app)

    try:
        response = client.post(
            "/api/v1/career/documents",
            files={"file": ("notes.csv", b"a,b\n1,2", "text/csv")},
        )

        assert response.status_code == 400
        assert response.json()["detail"] == "Unsupported document type"
    finally:
        app.dependency_overrides.clear()
