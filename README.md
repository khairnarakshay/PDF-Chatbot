# 📄 Conversational PDF RAG Assistant

A Retrieval-Augmented Generation (RAG) application that enables users to upload PDF documents and ask natural language questions about their content using Google Gemini, LangChain, and ChromaDB.

The application supports conversational memory, semantic search, and password-protected PDF handling, providing an intelligent chat experience over uploaded documents.

---

# 🚀 Features

- Upload PDF documents
- Ask questions in natural language
- Conversational AI with chat history
- Semantic search using vector embeddings
- ChromaDB vector database
- LangChain LCEL implementation
- Google Gemini integration
- Password-protected PDF support
- Interactive chat interface
- FastAPI REST APIs
- Exception handling and validation
- Session-based conversations

---

# 📸 Screenshots

Example:

```
## Home Page

<p align="center">
  <img src="screenshots/home.png" width="45%">
  <img src="screenshots/chat.png" width="45%">
</p>

---

## Upload PDF

![Upload PDF](uploads/upload.png)

---

## Chat Interface

![Chat](uploads/chat.png)

---

## Password Protected PDF

![Password](uploads/password.png)
```

---

# 🏗 Project Architecture

```
                 +------------------+
                 |     Frontend     |
                 | HTML CSS JS      |
                 +--------+---------+
                          |
                          |
                    FastAPI APIs
                          |
          +---------------+----------------+
          |                                |
     Upload PDF                      Ask Question
          |                                |
          |                                |
 PDF Processing                  LangChain RAG Chain
          |                                |
 Chunk Documents                     Retriever
          |                                |
 Generate Embeddings             ChromaDB Vector Store
          |                                |
      ChromaDB                      Google Gemini
          |                                |
          +---------------+----------------+
                          |
                    Response to User
```

---

# 🛠 Tech Stack

## Backend

- Python
- FastAPI
- LangChain
- ChromaDB
- Google Gemini API
- Pydantic

## AI

- LangChain LCEL
- RunnableWithMessageHistory
- HuggingFace Embeddings
- all-MiniLM-L6-v2

## Frontend

- HTML
- CSS
- Bootstrap
- JavaScript

---

# 📂 Project Structure

```
app
│
├── api
│   └── routes
│       ├── upload.py
│       └── chat.py
│
├── db
│   └── chroma_db
│
├── services
│   ├── pdf_services.py
│   ├── pdf_security_service.py
│   ├── vector_store_services.py
│   └── rag_chain_service.py
│
├── templates
│   └── index.html
│
├── static
│   ├── css
│   └── js
│
├── uploads
│
└── main.py
```

---

# ⚙️ Installation

## Clone Repository

```bash
git clone https://github.com/yourusername/pdf-rag-assistant.git

cd pdf-rag-assistant
```

---

## Create Virtual Environment

Windows

```bash
python -m venv venv

venv\Scripts\activate
```

Linux

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Environment Variables

Create a `.env` file.

```env
GOOGLE_API_KEY=YOUR_GOOGLE_API_KEY
```

---

## Run Application

```bash
uvicorn app.main:app --reload
```

Application URL

```
http://127.0.0.1:8000
```

Swagger Documentation

```
http://127.0.0.1:8000/docs
```

---

# API Endpoints

## Upload PDF

```
POST /upload-pdf
```

### Request

Form Data

```
file
password (optional)
```

### Response

Success

```json
{
    "status":"100",
    "message":"PDF Uploaded Successfully"
}
```

Password Required

```json
{
    "status":"102",
    "message":"PDF password required"
}
```

Invalid Password

```json
{
    "status":"103",
    "message":"Invalid PDF Password"
}
```

---

## Ask Question

```
POST /ask
```

Request

```json
{
    "question":"Summarize this document",
    "collection_name":"sample.pdf",
    "session_id":"session123"
}
```

Response

```json
{
    "status":"200",
    "answer":"Generated answer..."
}
```

---

# How It Works

## Step 1

Upload a PDF.

↓

## Step 2

If encrypted,

User is prompted for the password.

↓

## Step 3

PDF is processed into text chunks.

↓

## Step 4

Chunks are converted into vector embeddings.

↓

## Step 5

Embeddings are stored in ChromaDB.

↓

## Step 6

User asks a question.

↓

## Step 7

Retriever fetches relevant chunks.

↓

## Step 8

LangChain combines retrieved context with the user query.

↓

## Step 9

Google Gemini generates the final answer.

---

# Key Concepts Implemented

- Retrieval-Augmented Generation (RAG)
- Semantic Search
- Vector Embeddings
- ChromaDB
- Prompt Engineering
- LangChain LCEL
- RunnableWithMessageHistory
- Session-based Conversation
- PDF Parsing
- Password Protected PDF Handling
- FastAPI REST APIs

---

# Future Improvements

- User Authentication
- PostgreSQL Integration
- pgvector
- Docker Support
- Kubernetes Deployment
- Source Citation
- Streaming Responses
- Multi-user Support
- Chat History Database
- Multiple PDF Collections
- Cloud Deployment (AWS)

---

# Learning Outcomes

Through this project, I gained practical experience in:

- Building production-style AI applications
- FastAPI backend development
- LangChain architecture
- RAG implementation
- Vector databases
- Prompt engineering
- Google Gemini API integration
- REST API design
- Frontend-backend communication
- Error handling and validation

---

# Author

**Akshay Khairnar**

Backend Developer | Python | Django | FastAPI | Generative AI

GitHub:
https://github.com/khairnarakshay

LinkedIn:
https://www.linkedin.com/in/akshaykhairnar-backend-developer/

---

# License

This project is licensed under the MIT License.

---

⭐ If you found this project useful, consider giving it a Star!
