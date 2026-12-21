# Medical Assistant Chatbot

A RAG-based Medical Assistant Chatbot built with **FastAPI**, **Streamlit**, **LangChain**, **Google Gemini**, and **Pinecone**. Upload medical PDF documents and ask questions grounded in their content.

**Live Demo:** https://medicalassistantchatbot-irsoucimuyc8aor28z73hy.streamlit.app/

## Features

- **PDF Upload & Indexing:** Upload one or more `.pdf` files, split them into chunks, generate embeddings with `gemini-embedding-2-preview`, and store vectors in Pinecone (`medical-index`).
- **Context-Aware Q&A:** Retrieve relevant chunks from Pinecone and generate concise answers with `gemini-2.5-flash`.
- **Chat UI:** Interactive Streamlit interface with chat history.

## Project Structure

```text
MedicalAssistantChatbot/
├── client/                 # Streamlit frontend
│   ├── app.py
│   ├── config.py
│   ├── components/         # UI components (chatUI, upload, history_download)
│   └── utils/api.py        # API client for FastAPI backend
└── server/                 # FastAPI backend
    ├── main.py
    ├── modules/            # LLM chain & Pinecone vectorstore loader
    └── routes/             # /upload-pdfs and /ask/ endpoints
```

## Quick Start

### 1. Environment Variables

Create `server/.env`:

```env
GOOGLE_API_KEY=your_google_api_key
PINECONE_API_KEY=your_pinecone_api_key
```

### 2. Run Backend (FastAPI)

```bash
cd server
uvicorn main:app --reload
```

### 3. Run Frontend (Streamlit)

```bash
cd client
streamlit run app.py
```
