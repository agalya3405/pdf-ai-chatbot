
import streamlit as st
import tempfile
import os
import hashlib
import traceback

from ingest import load_pdf, split_documents, create_vectorstore
from rag_pipeline import retrieve_chunks, generate_answer


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="PDF AI Chatbot",
    page_icon="📄",
    layout="wide"
)


# --------------------------------------------------
# SESSION STATE INITIALIZATION
# --------------------------------------------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "vectorstore" not in st.session_state:
    st.session_state.vectorstore = None

if "pdf_hash" not in st.session_state:
    st.session_state.pdf_hash = None

if "pdf_name" not in st.session_state:
    st.session_state.pdf_name = None


# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------

with st.sidebar:

    st.title("📄 PDF AI Chatbot")

    st.caption("Chat with your documents using AI.")

    st.divider()

    st.subheader("📂 Upload Document")

    uploaded_file = st.file_uploader(
        "Choose a PDF file",
        type=["pdf"],
        help="Upload a PDF to ask questions about its content."
    )

    st.divider()

    st.subheader("💬 Conversation")

    if st.button(
        "🧹 Clear Chat",
        use_container_width=True,
        key="clear_chat"
    ):
        st.session_state.messages = []
        st.rerun()

    if st.session_state.pdf_name:
        st.success(
            f"📄 Loaded: {st.session_state.pdf_name}"
        )
    else:
        st.info("Upload a PDF to get started.")

    st.divider()

    st.caption(
        "Powered by Streamlit, LangChain, FAISS, "
        "Hugging Face and Gemini."
    )


# --------------------------------------------------
# MAIN HEADER
# --------------------------------------------------

st.title("🤖 PDF AI Assistant")

st.markdown(
    "Ask questions about your PDF and get "
    "context-based answers with source page references."
)


# --------------------------------------------------
# PROCESS UPLOADED PDF
# --------------------------------------------------

if uploaded_file is not None:

    pdf_bytes = uploaded_file.getvalue()

    current_hash = hashlib.sha256(
        pdf_bytes
    ).hexdigest()

    if current_hash != st.session_state.pdf_hash:

        # Clear old document data when a new PDF is selected
        st.session_state.vectorstore = None
        st.session_state.pdf_hash = None
        st.session_state.pdf_name = None
        st.session_state.messages = []

        temp_path = None

        with st.spinner(
            "⏳ Processing PDF... Extracting text and creating embeddings."
        ):

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(pdf_bytes)
                    temp_path = temp_file.name

                # Extract text
                documents = load_pdf(temp_path)

                if not documents:
                    raise ValueError(
                        "No readable text found in the PDF."
                    )

                # Split text into chunks
                chunks = split_documents(documents)

                if not chunks:
                    raise ValueError(
                        "No text chunks were created."
                    )

                # Create FAISS vectorstore
                vectorstore = create_vectorstore(chunks)

                # Save document information
                st.session_state.vectorstore = vectorstore
                st.session_state.pdf_hash = current_hash
                st.session_state.pdf_name = uploaded_file.name

                st.success(
                    "✅ PDF processed successfully! "
                    "You can now ask questions."
                )

            except Exception:

                st.error(
                    "❌ Error while processing the PDF."
                )

                st.code(
                    traceback.format_exc()
                )

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)


# --------------------------------------------------
# CHAT HISTORY DISPLAY
# --------------------------------------------------

st.subheader("💬 Chat History")

if st.session_state.messages:

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):

            st.markdown(message["content"])

else:

    st.info(
        "👋 Welcome! Upload a PDF from the sidebar "
        "and ask your first question."
    )


# --------------------------------------------------
# CHAT INPUT
# --------------------------------------------------

question = st.chat_input(
    "Ask a question about your PDF..."
)


# --------------------------------------------------
# GENERATE ANSWER
# --------------------------------------------------

if question:

    if st.session_state.vectorstore is None:

        st.warning(
            "⚠️ Please upload and process a PDF first."
        )

    else:

        # Save user question
        st.session_state.messages.append({
            "role": "user",
            "content": question
        })

        try:

            with st.spinner(
                "🤖 Searching your PDF and generating an answer..."
            ):

                # Retrieve relevant chunks from FAISS
                relevant_chunks = retrieve_chunks(
                    st.session_state.vectorstore,
                    question,
                    k=3
                )

                # Generate answer using Gemini
                answer = generate_answer(
                    question,
                    relevant_chunks
                )

                # Format Gemini response if necessary
                if isinstance(answer, list):

                    answer = "\n".join(
                        item["text"]
                        for item in answer
                        if isinstance(item, dict)
                        and item.get("type") == "text"
                    )

                # Ensure answer is a string
                if not isinstance(answer, str):
                    answer = str(answer)

                # Extract source page numbers
                source_pages = sorted({
                    chunk.metadata.get("page", 0) + 1
                    for chunk in relevant_chunks
                    if isinstance(
                        chunk.metadata.get("page", 0),
                        int
                    )
                })

                # Add source page references
                if source_pages:

                    answer += (
                        "\n\n📄 **Source Pages:** "
                        + ", ".join(
                            map(str, source_pages)
                        )
                    )

        except Exception:

            answer = (
                "❌ Sorry, an error occurred while "
                "generating the answer. Please try again."
            )

            st.error(
                "Error while generating the answer."
            )

            st.code(
                traceback.format_exc()
            )

        # Save assistant response
        st.session_state.messages.append({
            "role": "assistant",
            "content": answer
        })

        # Refresh UI to render complete chat history
        st.rerun()
