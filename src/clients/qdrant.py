from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams, Distance

from src.config import Config

qdrant = QdrantClient(Config.qdrant_url)

collections = qdrant.get_collections().collections
if not qdrant.collection_exists(collection_name=Config.qdrant_collection):
    qdrant.create_collection(
        collection_name=Config.qdrant_collection,
        vectors_config=VectorParams(
            size=Config.vector_size,
            distance=Distance.COSINE
        )
    )
