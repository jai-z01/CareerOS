from io import BytesIO

import pymupdf
from docx import Document


def extract_text(media_type: str, content: bytes) -> str:
    if media_type == "text/plain":
        return content.decode("utf-8", errors="replace").strip()

    if media_type == "application/pdf":
        text_parts: list[str] = []
        with pymupdf.open(stream=content, filetype="pdf") as pdf:
            for page in pdf:
                text_parts.append(page.get_text())
        return "\n".join(text_parts).strip()

    if media_type in {
        "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    }:
        document = Document(BytesIO(content))
        return "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        ).strip()

    raise ValueError("Unsupported document type")
