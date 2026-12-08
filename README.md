# 📄 PDF AI Chatbot

An AI-powered PDF chatbot that allows users to ask questions about PDF documents and receive context-aware answers using Retrieval-Augmented Generation (RAG).

## 🚀 Project Overview

The PDF AI Chatbot extracts text from PDF documents, divides it into smaller chunks, converts the text into embeddings, and stores them in a FAISS vector database.

When a user asks a question, the system retrieves the most relevant information from the PDF and uses Google's Gemini LLM to generate an answer based on the retrieved context.

## ✨ Features

- PDF document loading and text extraction
- Text chunking with overlapping segments
- Semantic search using Hugging Face embeddings
- Vector storage and similarity search using FAISS
- Context-based answer generation using Gemini
- Retrieval-Augmented Generation (RAG) architecture
- Answers grounded in the provided PDF context

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | RAG pipeline orchestration |
| PyPDFLoader | PDF text extraction |
| Hugging Face | Text embeddings |
| FAISS | Vector database and similarity search |
| Google Gemini API | LLM-based answer generation |
| python-dotenv | Environment variable management |

## 🏗️ Architecture

```text
PDF Document
     ↓
PDF Loading (PyPDFLoader)
     ↓
Text Chunking
     ↓
Hugging Face Embeddings
     ↓
FAISS Vector Database
     ↓
User Question
     ↓
Similarity Search
     ↓
Relevant Context Retrieval
     ↓
Google Gemini LLM
     ↓
AI-Generated Answer
```

## 📂 Project Structure

```text
pdf-ai-chatbot/
│
├── data/
│   └── sample.pdf
│
├── vectorstore/
│
├── ingest.py
├── rag_pipeline.py
├── test_ingest.py
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/agalya3405/pdf-ai-chatbot.git
cd pdf-ai-chatbot
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the Gemini API Key

Create a `.env` file in the project root:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Get your API key from [Google AI Studio](https://aistudio.google.com/app/apikey).

**Important:** Never commit your `.env` file or expose your API key publicly.

### 5. Add a PDF document

Place your PDF file inside the `data/` folder.

The current test script uses:

```text
data/sample.pdf
```

### 6. Run the RAG pipeline test

```bash
python test_ingest.py
```

The application will process the PDF, retrieve relevant chunks, and generate an answer using Gemini.

## 🧠 How RAG Works

Retrieval-Augmented Generation combines information retrieval with LLM-based generation.

1. **Ingestion:** Extract text from the PDF.
2. **Chunking:** Split the extracted text into smaller sections.
3. **Embedding:** Convert chunks into numerical vector representations.
4. **Storage:** Store embeddings in FAISS.
5. **Retrieval:** Find relevant chunks based on the user's question.
6. **Generation:** Pass the retrieved context to Gemini to generate an answer.

## 🔮 Future Enhancements

- Streamlit-based interactive chatbot interface
- Support for uploading multiple PDF documents
- Chat history and conversational memory
- Improved document processing and retrieval
- Source references for generated answers

## 👩‍💻 Author

**Agalya S**

B.Tech Information Technology

GitHub: [agalya3405](https://github.com/agalya3405)

---

⭐ If you find this project interesting, feel free to explore the repository!
