import os
import json
from dotenv import load_dotenv

load_dotenv()

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sse_starlette.sse import EventSourceResponse
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_core.messages import HumanMessage, AIMessage
from langchain_text_splitters import RecursiveCharacterTextSplitter


from ingestion_graph.graph import graph as ingestion_graph
from retrieval_graph.graph import graph as retrieval_graph

import io

app = FastAPI(title="AI PDF Chatbot API")

# Allow Next.js frontend (port 3000) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Text splitter for chunking PDFs
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50,
)


class HistoryMessage(BaseModel):
    role: str
    content: str

class ChatRequest(BaseModel):
    message: str
    history: list[HistoryMessage] = []


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/api/ingest")
async def ingest_pdf(file: UploadFile = File(...)):
    """Upload a PDF, chunk it, and store embeddings in Qdrant."""
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are accepted")

    content = await file.read()
    reader = PdfReader(io.BytesIO(content))

    # Extract text from each page
    raw_docs = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text()
        if text and text.strip():
            raw_docs.append(
                Document(
                    page_content=text,
                    metadata={"source": file.filename, "page": i + 1},
                )
            )

    if not raw_docs:
        raise HTTPException(status_code=400, detail="Could not extract text from PDF")

    # Split into smaller chunks
    chunks = text_splitter.split_documents(raw_docs)

    # Run ingestion graph
    await ingestion_graph.ainvoke({"docs": chunks})

    return {
        "status": "ok",
        "filename": file.filename,
        "pages": len(raw_docs),
        "chunks": len(chunks),
    }


@app.post("/api/chat")
async def chat(request: ChatRequest):
    """Send a question and get a streamed response."""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    history_msgs = []
    for m in request.history:
        if m.role == "user":
            history_msgs.append(HumanMessage(content=m.content))
        else:
            history_msgs.append(AIMessage(content=m.content))

    async def generate():
        async for event in retrieval_graph.astream(
            {
                "query": request.message,
                "messages": history_msgs,
                "documents": [],
                "route": "",
            },
            stream_mode="messages",
        ):
            # event is a tuple (message_chunk, metadata)
            msg, metadata = event
            if hasattr(msg, "content") and msg.content:
                yield {"data": json.dumps({"content": msg.content})}

    return EventSourceResponse(generate())


@app.post("/api/chat/sync")
async def chat_sync(request: ChatRequest):
    """Non-streaming version (simpler, for testing)."""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    history_msgs = []
    for m in request.history:
        if m.role == "user":
            history_msgs.append(HumanMessage(content=m.content))
        else:
            history_msgs.append(AIMessage(content=m.content))

    result = await retrieval_graph.ainvoke(
        {
            "query": request.message,
            "messages": history_msgs,
            "documents": [],
            "route": "",
        }
    )

    last_message = result["messages"][-1]
    return {
        "response": last_message.content,
        "route": result.get("route", ""),
        "docs_used": len(result.get("documents", [])),
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)