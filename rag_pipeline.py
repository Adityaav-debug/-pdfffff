# rag_pipeline.py

from app.services.pdf_service import extract_text_from_pdf
from app.utils.chunking import chunk_text
from app.services.embedding_service import create_embeddings
from app.services.vector_store import store_embeddings, search_embeddings
from app.services.llm_service import generate_answer

# ✅ GLOBAL variable (VERY IMPORTANT)
qa_chain = None


# -------------------- PROCESS PDF --------------------
def process_pdf(pdf_path):
    global qa_chain

    print("\n📄 Loading PDF...")

    try:
        with open(pdf_path, "rb") as f:
            file_bytes = f.read()
    except FileNotFoundError:
        print("❌ Error: File not found.")
        return False

    # Extract text
    text = extract_text_from_pdf(file_bytes)

    if not text.strip():
        print("❌ Error: No text extracted.")
        return False

    print("✂️ Splitting text into chunks...")
    chunks = chunk_text(text)

    if not chunks:
        print("❌ Error: No chunks created.")
        return False

    print("🧠 Creating embeddings...")
    embeddings = create_embeddings(chunks)

    print("📦 Storing embeddings...")
    store_embeddings(embeddings, chunks)

    print("✅ PDF processed successfully!")

    # ✅ Create QA function wrapper (acts like chain)
    def qa_fn(query):
        context = search_embeddings(query)

        if not context:
            return {"answer": "No relevant context found."}

        answer = generate_answer(context, query)
        return {"answer": answer}

    # ✅ Assign to global qa_chain
    class QAChainWrapper:
        def invoke(self, inputs):
            return qa_fn(inputs["query"])

    qa_chain = QAChainWrapper()

    return True