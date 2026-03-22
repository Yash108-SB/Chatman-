from typing import Annotated, TypedDict  # Note: 'TypedDict', not 'TypeDict'
from langchain_core.documents import Document 
from langgraph.graph.message import add_messages 

class AgentState(TypedDict):
    query: str
    route: str
    messages: Annotated[list, add_messages]
    documents: list[Document]
