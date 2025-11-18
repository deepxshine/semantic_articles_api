from sentence_transformers import SentenceTransformer
import asyncio

from torch import Tensor

model = SentenceTransformer("all-MiniLM-L6-v2")


async def get_embeddings(text: str) -> Tensor:
	return await asyncio.to_thread(
		model.encode,
		text,
		convert_to_numpy=False
		)
