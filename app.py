import streamlit as st
from PyPDF2 import PdfReader
from difflib import get_close_matches

# ------------------ UI ------------------
st.set_page_config(page_title="PDF Q&A Tool", layout="wide")

st.title("📄 PDF Q&A Tool")
st.write("Upload a PDF and ask questions from it.")

# ------------------ Upload ------------------
uploaded_file = st.file_uploader("Upload your PDF", type="pdf")

if uploaded_file is not None:
    # ------------------ Read PDF ------------------
    pdf_reader = PdfReader(uploaded_file)

    text = ""
    for page in pdf_reader.pages:
        if page.extract_text():
            text += page.extract_text()

    if text.strip() == "":
        st.error("No text found in PDF.")
    else:
        st.success("PDF loaded successfully!")

        # ------------------ Question Input ------------------
        question = st.text_input("Ask a question:")

        if question:
            # Split text into lines
            lines = text.split("\n")

            # Find closest matches
            matches = get_close_matches(question, lines, n=3, cutoff=0.2)

            if matches:
                st.subheader("Answer:")
                for m in matches:
                    st.write("•", m)
            else:
                st.write("No relevant answer found.")

else:
    st.info("👆 Please upload a PDF to get started.")