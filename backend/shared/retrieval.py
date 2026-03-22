import os
from langchain_openai import OpenAIEmbeddings
from langchain_qdrant import QdrantVectorStore
from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams
from shared.configuration import BaseConfiguration

COLLECTION_NAME = "documents"

def _get_embeddings(config: BaseConfiguration):
    return OpenAIEmbeddings(
        model=config.embedding_model,
        openai_api_base="https://openrouter.ai/api/v1",
        openai_api_key=os.environ["OPENROUTER_API_KEY"],
    )

def _get_qdrant_client():
    return QdrantClient(
        url = os.environ["QDRANT_URL"],
        api_key = os.environ["QDRANT_API_KEY"],
    )

def _get_vector_store(config: BaseConfiguration = None):
    if config is None:
        config = BaseConfiguration()
    embeddings = _get_embeddings(config)
    client = _get_qdrant_client()

    # Recreate collection if it doesn't exist or has wrong dimensions
    if client.collection_exists(COLLECTION_NAME):
        collection_info = client.get_collection(COLLECTION_NAME)
        vector_size = collection_info.config.params.vectors.size
        if vector_size != 4096:
            client.delete_collection(COLLECTION_NAME)
            client.create_collection(
                collection_name=COLLECTION_NAME,
                vectors_config=VectorParams(size=4096, distance=Distance.COSINE),
            )
    else:
        client.create_collection(
            collection_name=COLLECTION_NAME,
            vectors_config=VectorParams(size=4096, distance=Distance.COSINE),
        )

    return QdrantVectorStore(
        client=client,
        collection_name=COLLECTION_NAME,
        embedding=embeddings,
    )

def make_retriever(config: BaseConfiguration = None):
    if config is None:
        config = BaseConfiguration()
    store  = _get_vector_store(config)
    return store.as_retriever(search_kwargs={"k" : config.k})

def add_documents(docs, config: BaseConfiguration = None):
    store = _get_vector_store(config)
    store.add_documents(docs)
    return store
