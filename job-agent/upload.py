from io import BytesIO

from docx import Document
from fastapi import APIRouter, HTTPException, UploadFile
from pypdf import PdfReader

router = APIRouter()
MAX_BYTES = 5 * 1024 * 1024


@router.post("/extract")
def extract(file: UploadFile):
    data = file.file.read(MAX_BYTES + 1)
    name = (file.filename or "").lower()

    if len(data) > MAX_BYTES:
        raise HTTPException(413, "The file is larger than 5 MB.")
    if not name.endswith((".pdf", ".docx")):
        raise HTTPException(415, "Upload a PDF or DOCX file.")

    try:
        if name.endswith(".pdf"):
            pages = PdfReader(BytesIO(data)).pages
            lines = [page.extract_text() or "" for page in pages]
        else:
            doc = Document(BytesIO(data))
            lines = [p.text for p in doc.paragraphs]
            lines += [c.text for t in doc.tables for r in t.rows for c in r.cells]
    except Exception:
        raise HTTPException(422, "Could not read this file.")

    text = "\n".join(lines).strip()
    if not text:
        raise HTTPException(422, "No text found. Scanned resumes are not supported.")
    return {"text": text[:20000]}