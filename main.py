from fastapi import FastAPI, UploadFile, File, Query
from fastapi.middleware.cors import CORSMiddleware
import shutil
import rag_pipeline

app = FastAPI()

# -------------------- CORS --------------------
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# -------------------- ROOT --------------------
@app.get("/")
def root():
    return {
        "status": "success",
        "message": "PDF Q&A API is running 🚀"
    }


# -------------------- UPLOAD --------------------
@app.post("/upload")
def upload_pdf(file: UploadFile = File(...)):
    try:
        # ✅ File type validation
        if not file.filename.lower().endswith(".pdf"):
            return {
                "status": "error",
                "message": "Only PDF files are allowed."
            }

        file_path = f"temp_{file.filename}"

        # ✅ Save file safely
        try:
            with open(file_path, "wb") as buffer:
                shutil.copyfileobj(file.file, buffer)
        except Exception:
            return {
                "status": "error",
                "message": "Failed to save uploaded file."
            }

        # ✅ Process PDF
        success = rag_pipeline.process_pdf(file_path)

        if not success:
            return {
                "status": "error",
                "message": "Failed to process PDF. It may be empty or corrupted."
            }

        return {
            "status": "success",
            "message": "File uploaded and processed successfully"
        }

    except Exception as e:
        return {
            "status": "error",
            "message": "Unexpected error during upload",
            "error": str(e)
        }


# -------------------- ASK --------------------
@app.get("/ask")
def ask_question(q: str = Query(..., description="Ask a question about the uploaded PDF")):
    try:
        # ✅ Validate query
        if not q.strip():
            return {
                "status": "error",
                "message": "Query cannot be empty."
            }

        # ✅ Check if PDF uploaded
        if rag_pipeline.qa_chain is None:
            return {
                "status": "error",
                "message": "No PDF uploaded. Please upload a document first."
            }

        # ✅ Run RAG pipeline
        result = rag_pipeline.qa_chain.invoke({"query": q})
        raw_answer = result.get("answer", "")

        # ✅ Clean answer
        clean_answer = raw_answer

        for prefix in ["Q:", "Answer:", "A:"]:
            clean_answer = clean_answer.replace(prefix, "")

        clean_answer = clean_answer.replace(q, "")
        clean_answer = clean_answer.strip()

        if not clean_answer:
            return {
                "status": "error",
                "message": "No relevant answer found in the document."
            }

        return {
            "status": "success",
            "question": q,
            "answer": clean_answer
        }

    except Exception as e:
        return {
            "status": "error",
            "message": "Error processing the question",
            "error": str(e)
        }