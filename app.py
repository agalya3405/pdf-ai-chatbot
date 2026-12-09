
import streamlit as st
import tempfile
import os
import hashlib
import traceback

from ingest import load_pdf, split_documents, create_vectorstore
from rag_pipeline import retrieve_chunks, generate_answer

st.set_page_config(
    page_title="PDF AI Chatbot",
    page_icon="📄"
)

st.title("📄 PDF AI Chatbot")
st.write("Ask questions from your PDF using AI.")

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "pdf_hash" not in st.session_state:
    st.session_state.pdf_hash = None

# PDF Upload
uploaded_file = st.file_uploader(
    "Upload your PDF",
    type=["pdf"]
)

# Process uploaded PDF
if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()
    current_hash = hashlib.sha256(pdf_bytes).hexdigest()

    if current_hash != st.session_state.pdf_hash:

        with st.spinner("Processing PDF..."):

            temp_path = None

            try:
                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(pdf_bytes)
                    temp_path = temp_file.name

                documents = load_pdf(temp_path)

                print("Number of documents loaded:", len(documents))

                if documents:
                      print("First document text:", documents[0].page_content[:300])

                chunks = split_documents(documents)

                print("Number of chunks created:", len(chunks))

                vectorstore = create_vectorstore(chunks)

                st.session_state.vectorstore = vectorstore
                st.session_state.pdf_hash = current_hash
                st.session_state.messages = []

                st.success("PDF processed successfully!")

            except Exception:
             st.error("Error processing PDF")
             st.code(traceback.format_exc())

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

# Display chat history
for message in st.session_state.messages:

    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
question = st.chat_input("Ask a question about your PDF")

if question:

    if st.session_state.vectorstore is None:

        st.warning("Please upload and process a PDF first.")

    else:

        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.write(question)

        with st.chat_message("assistant"):

            with st.spinner("Generating answer..."):

                relevant_chunks = retrieve_chunks(
                    st.session_state.vectorstore,
                    question
                )

                answer = generate_answer(
                    question,
                    relevant_chunks
                )

                # Format Gemini response
                if isinstance(answer, list):
                    answer = "\n".join(
                        item["text"]
                        for item in answer
                        if item.get("type") == "text"
                    )

                st.write(answer)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })
