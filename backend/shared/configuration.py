from dataclasses import dataclass, field

@dataclass
class BaseConfiguration:
    retriever_provider: str = "qdrant"
    k: int = 3
    query_model: str = "openrouter/qwen/qwen3-vl-235b-a22b-thinking"
    embedding_model: str = "qwen/qwen3-embedding-8b"
