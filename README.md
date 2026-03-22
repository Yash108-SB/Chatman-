<p align="center">
  <h1 align="center">🤖 Chatman</h1>
  <p align="center">
    <strong>AI-Powered PDF Q&A Chatbot with Retrieval-Augmented Generation (RAG)</strong>
  </p>
  <p align="center">
    Upload PDF documents • Ask natural-language questions • Get contextually grounded answers in real time
  </p>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/FastAPI-0.100+-009688?logo=fastapi&logoColor=white" alt="FastAPI" />
  <img src="https://img.shields.io/badge/Next.js-16-black?logo=next.js&logoColor=white" alt="Next.js" />
  <img src="https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=black" alt="React" />
  <img src="https://img.shields.io/badge/LangChain-🦜-green" alt="LangChain" />
  <img src="https://img.shields.io/badge/LangGraph-Agentic-purple" alt="LangGraph" />
  <img src="https://img.shields.io/badge/Qdrant-Vector%20DB-red?logo=qdrant" alt="Qdrant" />
  <img src="https://img.shields.io/badge/TypeScript-5-3178C6?logo=typescript&logoColor=white" alt="TypeScript" />
  <img src="https://img.shields.io/badge/TailwindCSS-4-06B6D4?logo=tailwindcss&logoColor=white" alt="TailwindCSS" />
</p>

---

## 📋 Table of Contents

- [Overview](#-overview)
- [Architecture](#-architecture)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [RAG Pipeline](#-rag-pipeline)
- [Key Features](#-key-features)
- [Getting Started](#-getting-started)
  - [Prerequisites](#prerequisites)
  - [Backend Setup](#backend-setup)
  - [Frontend Setup](#frontend-setup)
- [API Reference](#-api-reference)
- [Configuration](#-configuration)
- [Performance Metrics](#-performance-metrics)

---

## 🌟 Overview

**Chatman** is a full-stack AI-powered chatbot that enables users to upload PDF documents and ask natural-language questions about their content. It uses a **Retrieval-Augmented Generation (RAG)** architecture with agentic state-machine orchestration to deliver accurate, contextually grounded, real-time streamed answers.

The system intelligently routes queries — document-related questions trigger vector similarity search against uploaded PDFs, while general knowledge questions are answered directly — reducing unnecessary vector lookups by ~30% and improving response relevance.

---

## 🏗 Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         FRONTEND                                │
│  Next.js 16 · React 19 · TypeScript · TailwindCSS 4            │
│  ┌───────────┐  ┌──────────────┐  ┌──────────────────────┐     │
│  │ File      │  │ Chat Input   │  │ WebGL Shader         │     │
│  │ Upload    │  │ + SSE Stream │  │ Animated Background  │     │
│  └─────┬─────┘  └──────┬───────┘  └──────────────────────┘     │
│        │               │                                        │
└────────┼───────────────┼────────────────────────────────────────┘
         │  REST API     │  SSE (Server-Sent Events)
         ▼               ▼
┌─────────────────────────────────────────────────────────────────┐
│                         BACKEND                                  │
│  Python 3.11 · FastAPI · Uvicorn                                │
│                                                                  │
│  ┌─────────────────────────────────────────────────────────┐    │
│  │                   LangGraph Orchestration                │    │
│  │                                                          │    │
│  │  ┌──────────────────┐    ┌───────────────────────────┐  │    │
│  │  │ Ingestion Graph  │    │    Retrieval Graph        │  │    │
│  │  │  ┌────────────┐  │    │  ┌─────────────────────┐  │  │    │
│  │  │  │ ingest_docs│  │    │  │ check_query_type    │  │  │    │
│  │  │  └────────────┘  │    │  └──────┬──────────────┘  │  │    │
│  │  └──────────────────┘    │         │ conditional     │  │    │
│  │                          │    ┌────▼────┐ ┌────────┐ │  │    │
│  │                          │    │retrieve │ │ direct │ │  │    │
│  │                          │    │_docs    │ │_answer │ │  │    │
│  │                          │    └────┬────┘ └────┬───┘ │  │    │
│  │                          │         │           │     │  │    │
│  │                          │    ┌────▼────────┐  │     │  │    │
│  │                          │    │ generate    │  │     │  │    │
│  │                          │    │ _response   ├──┘     │  │    │
│  │                          │    └─────────────┘        │  │    │
│  │                          └───────────────────────────┘  │    │
│  └─────────────────────────────────────────────────────────┘    │
│                                                                  │
│  ┌──────────────┐  ┌──────────────┐  ┌───────────────────┐     │
│  │ PyPDF        │  │ LangChain    │  │ OpenRouter API    │     │
│  │ Text Extract │  │ Embeddings   │  │ Qwen3-VL-235B    │     │
│  └──────────────┘  └──────┬───────┘  └───────────────────┘     │
│                           │                                      │
└───────────────────────────┼──────────────────────────────────────┘
                            │
                   ┌────────▼────────┐
                   │   Qdrant Cloud  │
                   │  Vector Database│
                   │  4096-dim cosine│
                   └─────────────────┘
```

---

## 🛠 Tech Stack

### Backend

| Technology | Purpose |
|---|---|
| **Python 3.11** | Core backend language |
| **FastAPI** | Async REST API framework with auto-generated docs |
| **Uvicorn** | ASGI server |
| **LangGraph** | Agentic state-machine orchestration (2 graphs, 4+ nodes) |
| **LangChain** | LLM abstraction, embeddings, document processing |
| **Qwen3-VL-235B** | 235B-parameter LLM for inference (via OpenRouter) |
| **Qwen3-Embedding-8B** | 8B-parameter model for 4,096-dim text embeddings |
| **OpenRouter API** | Unified LLM gateway |
| **Qdrant Cloud** | Managed vector database with cosine similarity search |
| **PyPDF** | PDF text extraction |
| **RecursiveCharacterTextSplitter** | Document chunking (500 tokens / 50 overlap) |
| **SSE-Starlette** | Server-Sent Events for real-time streaming |
| **Pydantic** | Request/response schema validation |

### Frontend

| Technology | Purpose |
|---|---|
| **Next.js 16** | React meta-framework (App Router) |
| **React 19** | UI component library |
| **TypeScript 5** | Type-safe JavaScript |
| **TailwindCSS 4** | Utility-first CSS framework |
| **HeroUI** | Enterprise-grade UI component library |
| **Radix UI** | Accessible, unstyled UI primitives |
| **shadcn/ui** | Component collection built on Radix |
| **Framer Motion** | Declarative animations and transitions |
| **Lucide React** | Icon library |
| **WebGL / GLSL** | Custom shader-based animated backgrounds |
| **Three.js** | 3D graphics library |
| **next-themes** | Dark/light mode theming |

---

## 📁 Project Structure

```
Chatman/
├── backend/
│   ├── main.py                    # FastAPI app — 3 API endpoints
│   ├── langgraph.json             # LangGraph configuration
│   ├── .env                       # Environment variables (API keys)
│   ├── ingestion_graph/
│   │   ├── graph.py               # Document ingestion state machine
│   │   ├── state.py               # Ingestion graph state schema
│   │   └── configuration.py       # Ingestion config
│   ├── retrieval_graph/
│   │   ├── graph.py               # 4-node retrieval state machine
│   │   ├── state.py               # Retrieval graph state schema
│   │   ├── prompts.py             # System prompts (router + response)
│   │   ├── utils.py               # Document formatting utilities
│   │   └── configuration.py       # Retrieval config (models, top-K)
│   └── shared/
│       ├── configuration.py       # Base config (models, embeddings, K=3)
│       ├── retrieval.py           # Qdrant vector store + retriever logic
│       └── utils.py               # Model loader (OpenRouter, Google)
│
├── frontend/
│   ├── app/
│   │   ├── page.tsx               # Main chat page (landing + chat UI)
│   │   ├── layout.tsx             # Root layout (Inter font, providers)
│   │   └── globals.css            # Global styles and animations
│   ├── components/
│   │   ├── chat-input.tsx         # Chat input bar with send button
│   │   ├── chat-message.tsx       # Message bubbles (user/AI)
│   │   ├── file-upload.tsx        # PDF upload with toast notifications
│   │   ├── shader-background.tsx  # Custom WebGL GLSL plasma shader
│   │   ├── dotted-surface.tsx     # Animated dotted grid background
│   │   ├── providers.tsx          # Theme providers wrapper
│   │   └── ui/                    # shadcn/ui primitives
│   ├── lib/
│   │   ├── api-client.ts          # API client (ingest + SSE streaming)
│   │   └── utils.ts               # Utility functions (cn, generateId)
│   ├── types/                     # TypeScript type definitions
│   ├── package.json               # Dependencies and scripts
│   ├── tsconfig.json              # TypeScript configuration
│   └── next.config.ts             # Next.js configuration
│
└── README.md                      # This file
```

---

## 🔄 RAG Pipeline

### 1. Document Ingestion Pipeline

```
PDF Upload ──► PyPDF Text Extraction ──► RecursiveCharacterTextSplitter ──► Qwen3-Embedding-8B ──► Qdrant Cloud
                                          (500 tokens, 50 overlap)          (4,096 dimensions)      (cosine index)
```

1. User uploads a PDF via the `/api/ingest` endpoint
2. **PyPDF** extracts text from each page with metadata (source filename, page number)
3. **RecursiveCharacterTextSplitter** chunks text into 500-token segments with 50-token overlap
4. **LangGraph Ingestion Graph** processes chunks through the `ingest_docs` node
5. **Qwen3-Embedding-8B** generates 4,096-dimensional vector embeddings
6. Embeddings are stored in **Qdrant Cloud** with cosine similarity indexing

### 2. Query & Retrieval Pipeline

```
User Query ──► Router LLM ──┬── "retrieve" ──► Qdrant Top-3 Search ──► Context + LLM ──► Streamed Response
                             │
                             └── "direct"  ──► LLM Direct Answer ──► Streamed Response
```

1. User sends a query via the `/api/chat` endpoint
2. **Router node** (`check_query_type`) classifies the query using the LLM:
   - `"retrieve"` → needs document context
   - `"direct"` → general knowledge question
3. **Retrieval path**: Fetches top-3 semantically similar chunks from Qdrant, formats them as XML context, and generates a grounded response
4. **Direct path**: Answers the question without document retrieval
5. Response is streamed token-by-token via **Server-Sent Events (SSE)**

---

## ✨ Key Features

| Feature | Description |
|---|---|
| **PDF Upload & Processing** | Drag-and-drop PDF ingestion with automatic chunking and embedding |
| **Intelligent Query Routing** | LLM-based classification routes queries to retrieval or direct-answer paths |
| **Real-Time Streaming** | Token-by-token SSE streaming with animated wave-dot loading indicators |
| **RAG with Qdrant** | Semantic search over 4,096-dim embeddings with cosine similarity |
| **Agentic State Machines** | LangGraph orchestration with conditional edges and typed state |
| **WebGL Animated UI** | Custom GLSL plasma shader background with 16 animated light lines |
| **Session Persistence** | Chat history persists across page navigations (sessionStorage) |
| **Responsive Design** | Fully responsive layout with glassmorphism and backdrop blur effects |
| **Error Handling** | Graceful error states with toast notifications and auto-dismiss |
| **Dark Mode** | Built-in dark theme via next-themes |

---

## 🚀 Getting Started

### Prerequisites

- **Python 3.11+**
- **Node.js 18+** and npm
- **Qdrant Cloud** account ([sign up here](https://cloud.qdrant.io/))
- **OpenRouter** API key ([get one here](https://openrouter.ai/))

### Backend Setup

1. **Navigate to the backend directory:**

   ```bash
   cd backend
   ```

2. **Create a virtual environment and install dependencies:**

   ```bash
   python -m venv venv
   source venv/bin/activate    # On Windows: venv\Scripts\activate
   pip install fastapi uvicorn sse-starlette pypdf python-dotenv pydantic
   pip install langchain langchain-core langchain-openai langchain-google-genai langchain-text-splitters
   pip install langgraph langchain-qdrant qdrant-client
   ```

3. **Configure environment variables** — create a `.env` file:

   ```env
   OPENROUTER_API_KEY=your_openrouter_api_key
   QDRANT_URL=https://your-cluster.cloud.qdrant.io
   QDRANT_API_KEY=your_qdrant_api_key
   GOOGLE_API_KEY=your_google_api_key       # Optional, for Google models
   ```

4. **Start the backend server:**

   ```bash
   python main.py
   # or
   uvicorn main:app --host 0.0.0.0 --port 8000 --reload
   ```

   The API will be available at `http://localhost:8000`. Visit `/docs` for interactive Swagger documentation.

### Frontend Setup

1. **Navigate to the frontend directory:**

   ```bash
   cd frontend
   ```

2. **Install dependencies:**

   ```bash
   npm install
   ```

3. **Configure environment** — create a `.env.local` file:

   ```env
   NEXT_PUBLIC_API_URL=http://localhost:8000
   ```

4. **Start the development server:**

   ```bash
   npm run dev
   ```

   The app will be available at `http://localhost:3000`.

---

## 📡 API Reference

### `GET /health`

Health check endpoint.

**Response:**
```json
{ "status": "ok" }
```

---

### `POST /api/ingest`

Upload a PDF file for processing and embedding.

**Request:** `multipart/form-data` with a `file` field (PDF only)

**Response:**
```json
{
  "status": "ok",
  "filename": "document.pdf",
  "pages": 10,
  "chunks": 45
}
```

---

### `POST /api/chat`

Send a query and receive a streamed SSE response.

**Request Body:**
```json
{
  "message": "What is the main topic of the document?",
  "history": [
    { "role": "user", "content": "previous question" },
    { "role": "assistant", "content": "previous answer" }
  ]
}
```

**Response:** Server-Sent Events stream
```
data: {"content": "The"}
data: {"content": " main"}
data: {"content": " topic"}
...
```

---

### `POST /api/chat/sync`

Non-streaming version for testing.

**Response:**
```json
{
  "response": "The main topic is...",
  "route": "retrieve",
  "docs_used": 3
}
```

---

## ⚙ Configuration

Configuration is managed via dataclasses in `backend/shared/configuration.py`:

| Parameter | Default | Description |
|---|---|---|
| `retriever_provider` | `"qdrant"` | Vector store provider |
| `k` | `3` | Number of documents to retrieve per query |
| `query_model` | `openrouter/qwen/qwen3-vl-235b-a22b-thinking` | LLM for inference |
| `embedding_model` | `qwen/qwen3-embedding-8b` | Model for embeddings |
| `router_model` | `openrouter/qwen/qwen3-vl-235b-a22b-thinking` | LLM for query routing |

### Embedding Details

| Property | Value |
|---|---|
| Model | Qwen3-Embedding-8B |
| Dimensions | 4,096 |
| Distance metric | Cosine similarity |
| Chunk size | 500 tokens |
| Chunk overlap | 50 tokens |

---

## 📊 Performance Metrics

| Metric | Value |
|---|---|
| LLM parameter count | **235 billion** (Qwen3-VL-235B) |
| Embedding dimensions | **4,096** |
| Top-K retrieval depth | **3** chunks per query |
| Document chunk size | **500 tokens** with **50-token** overlap |
| Retrieval graph nodes | **4** (with conditional routing) |
| LangGraph state machines | **2** (ingestion + retrieval) |
| API endpoints | **3** + 1 health check |
| Streaming protocol | **SSE** (token-by-token) |
| Frontend components | **6+** custom components |
| WebGL shader lines | **16** animated plasma lines |
| Ingestion speed (10-page PDF) | **~5 seconds** |
| Ingestion speed (50-page PDF) | **~15 seconds** |

---

## 📄 License

This project is for educational and portfolio purposes.

---

<p align="center">
  Built with ❤️ using LangGraph, LangChain, FastAPI, Qdrant, and Next.js
</p>
