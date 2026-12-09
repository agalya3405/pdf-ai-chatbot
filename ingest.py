
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS


def load_pdf(file_path):
    loader = PyPDFLoader(file_path)
    documents = loader.load()

    # Remove pages that contain no extractable text
    documents = [
        doc for doc in documents
        if doc.page_content and doc.page_content.strip()
    ]

    if not documents:
        raise ValueError(
            "No readable text found in this PDF. "
            "It may be a scanned PDF that requires OCR."
        )

    print("Pages containing text:", len(documents))

    return documents


def split_documents(documents):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    chunks = text_splitter.split_documents(documents)

    if not chunks:
        raise ValueError(
            "Text was extracted, but no chunks were created."
        )

    print("Chunks created:", len(chunks))

    return chunks



def create_vectorstore(chunks):

    print("Number of chunks:", len(chunks))

    if not chunks:
        raise ValueError("No chunks found from the PDF!")

    texts = [chunk.page_content for chunk in chunks]

    print("First chunk text:", texts[0][:200])

    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    # Test embedding generation
    test_embedding = embeddings.embed_documents(texts[:1])

    print("Test embedding length:", len(test_embedding))
    print("Embedding dimensions:", len(test_embedding[0]))

    vectorstore = FAISS.from_documents(
        chunks,
        embeddings
    )

    vectorstore.save_local("vectorstore")

    print("Embeddings created and stored in FAISS!")

    return vectorstore
