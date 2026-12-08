
import logging

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.llm_service import generate_answer

import re
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Lock

from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

from fastapi import File, UploadFile
from app.vector_store import store_document, collection
from app.pdf_loader import extract_pdf_text
from app.text_chunker import create_chunks

app = FastAPI(
    title="RAG Document Assistant",
    description="AI-powered document question-answering system",
    version="1.0.0"
)

logger = logging.getLogger(__name__)


class QuestionRequest(BaseModel):
    question: str = Field(min_length=1, max_length=1000)


@app.get("/")
def home():
    return {
        "application": "RAG Document Assistant",
        "status": "running"
    }


@app.post("/ask")
def ask_question(request: QuestionRequest):

    question = request.question.strip()

    if not question:
        raise HTTPException(
            status_code=400,
            detail="Question cannot be empty"
        )

    try:
        answer = generate_answer(question)

        return {
            "question": question,
            "answer": answer
        }

    except Exception:
        logger.exception("RAG request failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process the question"
        )


MAX_FILE_SIZE = 10 * 1024 * 1024

upload_lock = Lock()


@app.post("/upload")
def upload_document(file: UploadFile = File(...)):

    filename = file.filename or ""

    if not re.fullmatch(
        r"[A-Za-z0-9_ -]+\.pdf",
        filename,
        re.IGNORECASE
    ):
        raise HTTPException(
            status_code=400,
            detail="Please upload a PDF with a valid filename"
        )

    content = file.file.read(MAX_FILE_SIZE + 1)

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size exceeds 10 MB"
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file"
        )

    try:

        with TemporaryDirectory() as temp_dir:

            file_path = Path(temp_dir) / filename
            file_path.write_bytes(content)

            try:
                documents = extract_pdf_text(str(file_path))
                chunks = create_chunks(documents)

            except Exception:
                raise HTTPException(
                    status_code=422,
                    detail="Unable to read PDF"
                )

            if not chunks:
                raise HTTPException(
                    status_code=422,
                    detail="PDF contains no extractable text"
                )

            if len(chunks) > 50:
                raise HTTPException(
                    status_code=422,
                    detail="Document exceeds the 50-chunk demo limit"
                )

            with upload_lock:

                existing = collection.get(
                    where={"source": filename},
                    limit=1
                )

                if existing["ids"]:
                    raise HTTPException(
                        status_code=409,
                        detail="Document already indexed"
                    )

                total_chunks = store_document(str(file_path))

            return {
                "message": "Document uploaded successfully",
                "filename": filename,
                "total_chunks": total_chunks,
                "status": "ready"
            }

    except HTTPException:
        raise

    except Exception:
        logger.exception("Document upload failed")

        raise HTTPException(
            status_code=500,
            detail="Unable to process document"
        )


app.mount(
    "/static",
    StaticFiles(directory="frontend"),
    name="static"
)


@app.get("/dashboard")
def dashboard():
    return FileResponse("frontend/index.html")

