import uuid
from typing import List
from langchain_core.documents import Document

def reduce_docs(existing: list[Document], new) -> list[Document]:
    """Reducer: handles adding/deleting documents in graph state."""
    if new == "delete":
        return []
    
    if isinstance(new, list):
        existing_ids= {doc.metadata.get("id") for doc in existing}
        for doc in new:
            if isinstance(doc, Document):
                if "id" not in doc.metadata:
                    doc.metadata["id"] = str(uuid.uuid4())
                if doc.metadata["id"] not in existing_ids:
                    existing.append(doc)

    return existing 
