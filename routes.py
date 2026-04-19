from fastapi import APIRouter, UploadFile, File, HTTPException
from typing import List

router = APIRouter()

# store uploaded filenames (temporary memory)
uploaded_files: List[str] = []


# ✅ UPLOAD ROUTE (WORKS WITH SWAGGER FILE PICKER)
@router.post("/upload")
async def upload_pdfs(files: List[UploadFile] = File(...)):
    global uploaded_files

    if not files:
        raise HTTPException(status_code=400, detail="No files uploaded")

    uploaded_files = []

    for file in files:
        if not file.filename.endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail=f"{file.filename} is not a PDF"
            )

        uploaded_files.append(file.filename)

    return {
        "message": "Files uploaded successfully",
        "files": uploaded_files
    }


# ✅ ASK ROUTE (for frontend testing)
@router.post("/ask")
async def ask_question(question: dict):
    if not uploaded_files:
        return {"answer": "⚠️ Upload a PDF first"}

    q = question.get("question", "")

    return {
        "answer": f"📄 Based on {uploaded_files}: You asked -> {q}"
    }


# ✅ HEALTH CHECK
@router.get("/")
async def root():
    return {"message": "Routes working 🚀"}