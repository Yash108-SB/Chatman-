from langchain_core.documents import Document

def format_doc(doc: Document) -> str:
    """Format a document as XML."""
    metadata = doc.metadata
    meta_str = " ".join(f'{k}="{v}"' for k, v in metadata.items() if k != 'id')
    return f"<document {meta_str}>\n{doc.page_content}\n</document>"

def format_docs(docs: list[Document]) -> str:
    """Format a list of documents as XML block."""
    if not docs:
        return "<documents>\nNo documents found.\n<documents>"
    formatted= "\n\n".join(format_doc(doc) for doc in docs)
    return f"<documents>\n{formatted}\n</documents>"