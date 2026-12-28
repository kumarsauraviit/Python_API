
from fastapi import FastAPI, UploadFile, HTTPException, File
from pathlib import Path
from uuid import uuid4

app = FastAPI(
    title="Resume Upload API",
    description="API for uploading and managing resumes"
)

UPLOAD_DIR = Path("uploads")
UPLOAD_DIR.mkdir(exist_ok=True)

MAX_FILE_SIZE = 5 * 1024 * 1024


@app.post("/files/upload", status_code=201)
async def upload_file(file: UploadFile = File(...)):

    content = await file.read(MAX_FILE_SIZE + 1)

    if not content:
        raise HTTPException(
            status_code=400,
            detail="File cannot be empty"
        )

    if len(content) > MAX_FILE_SIZE:
        raise HTTPException(
            status_code=413,
            detail="File size cannot exceed 5 MB"
        )

    if not file.filename or not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=415,
            detail="Only PDF files are allowed"
        )

    if not content.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=415,
            detail="Invalid PDF file"
        )

    file_id = uuid4()
    stored_filename = f"{file_id}.pdf"

    file_path = UPLOAD_DIR / stored_filename

    with open(file_path, "wb") as f:
        f.write(content)

    await file.close()

    return {
        "file_id": str(file_id),
        "original_filename": file.filename,
        "stored_filename": stored_filename,
        "file_size": len(content),
        "content_type": file.content_type
    }


@app.get("/")
def home():
    return {
        "message": "Resume API is running"
    }
