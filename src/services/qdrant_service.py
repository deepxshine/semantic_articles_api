import uuid
from fastapi import HTTPException
from src.logger import logger
from src.config import Config
from src.clients.qdrant import qdrant


def retrieve_article_from_qdrant(article_id: str):
	result = qdrant.retrieve(
		collection_name=Config.qdrant_collection,
		ids=[str(article_id)],
		with_vectors=True,
		with_payload=True,
	)

	if not result:
		logger.debug(f"Статья {article_id} не найдена в Qdrant")
		raise HTTPException(status_code=404, detail="Статья не найдена")

	point = result[0]
	payload = point.payload

	return {
		"id": str(uuid.UUID(point.id)),
		"title": payload.get("title"),
		"content": payload.get("content"),
		"vector_length": len(point.vector),
	}


def create_article_to_qdrant(
	article_id: uuid.UUID, title: str, content: str, vector: list[float]
	):
	logger.debug(f"Добавление статьи {article_id} в Qdrant")

	qdrant.upsert(
		collection_name=Config.qdrant_collection,
		points=[{
			"id": str(article_id),
			"vector": vector,
			"payload": {
				"title": title,
				"content": content,
			},
		}],
	)

	logger.info(f"Статья {article_id} успешно добавлена в Qdrant")


def search_in_qdrant(query_vector: list[float], limit: int = 5):
	logger.debug("Выполняется поиск в Qdrant")
	results = qdrant.search(
		collection_name=Config.qdrant_collection,
		query_vector=query_vector,
		limit=limit,
		with_payload=True,
	)

	if not results:
		logger.info("Поиск в Qdrant не дал результатов")
		raise HTTPException(status_code=404, detail="Результаты не найдены")

	logger.info(f"Найдено {len(results)} результатов в Qdrant")
	return results
