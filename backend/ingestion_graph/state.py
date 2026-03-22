from typing import TypedDict, Annotated
from langchain_core.documents import Document
from shared.state import reduce_docs


class IndexState(TypedDict):
    docs: Annotated[list[Document], reduce_docs]