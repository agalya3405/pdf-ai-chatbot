# 📄 PDF AI Chatbot

An AI-powered PDF chatbot that allows users to upload PDF documents and ask questions about their content. The application uses Retrieval-Augmented Generation (RAG) to retrieve relevant information and generate context-based answers with source page references.

## 🚀 Features

- Upload PDF documents
- Extract and split PDF text into chunks
- Generate text embeddings using Hugging Face
- Store and retrieve embeddings using FAISS
- Semantic search for relevant document content
- Generate answers using Google Gemini
- Display source page references
- Interactive chat interface using Streamlit
- Chat history management
- Clear Chat functionality
- Error handling for PDF processing and answer generation

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- PyPDFLoader
- Hugging Face Sentence Transformers
- FAISS
- Google Gemini API
- Git and GitHub

## 🔄 Application Workflow

1. Upload a PDF document.
2. Extract text using PyPDFLoader.
3. Split the extracted text into smaller chunks.
4. Convert chunks into embeddings using Hugging Face.
5. Store embeddings in the FAISS vector database.
6. Retrieve relevant chunks based on the user's question.
7. Send the question and retrieved context to Gemini.
8. Generate and display the answer with source page references.

## 📂 Project Structure

```text
pdf-ai-chatbot/
│
├── app.py
├── ingest.py
├── rag_pipeline.py
├── requirements.txt
├── .env
├── .gitignore
├── README.md
│
├── data/
│   └── sample.pdf
│
└── vectorstore/
```

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/agalya3405/pdf-ai-chatbot.git
cd pdf-ai-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure the Gemini API key

Create a `.env` file:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

### 6. Run the application

```bash
streamlit run app.py
```

## 🧠 Concepts Demonstrated

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Text Embeddings
- Vector Databases
- Large Language Models (LLMs)
- Document Processing
- Prompt Engineering

## 👩‍💻 Developer

Agalya S

B.Tech Information Technology

GitHub: [agalya3405](https://github.com/agalya3405)
