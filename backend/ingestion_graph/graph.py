from langgraph.graph import StateGraph, START, END
from ingestion_graph.state import IndexState
from shared.retrieval import add_documents


async def ingest_docs(state: IndexState):
    """Take documents from state and store them in Qdrant."""
    docs = state.get("docs", [])
    if not docs:
        return {"docs": "delete"}

    add_documents(docs)
    return {"docs": "delete"}


# Build the graph
builder = StateGraph(IndexState)
builder.add_node("ingest_docs", ingest_docs)
builder.add_edge(START, "ingest_docs")
builder.add_edge("ingest_docs", END)

graph = builder.compile()