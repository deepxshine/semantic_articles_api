import uuid
from fastapi import HTTPException

from src.embeddings import get_embeddings
from src.logger import logger
from src.schemas import Article
from src.services.cache_service import get_cached_article, set_cached_article
from src.services.qdrant_service import (
	create_article_to_qdrant,
	retrieve_article_from_qdrant, search_in_qdrant,
)


async def get_article_logic(article_id: str, redis):
	cache_key = f"article:{article_id}"

	cached = await get_cached_article(redis, cache_key)
	if cached:
		return cached

	article_data = retrieve_article_from_qdrant(article_id)

	await set_cached_article(redis, cache_key, article_data)

	logger.info(f"Статья {article_id} получена из Qdrant и закэширована")
	return article_data


async def create_article_logic(article: Article):
	try:
		article_id = uuid.uuid4()
		vector = (await get_embeddings(article.content)).tolist()
		create_article_to_qdrant(
			article_id=article_id,
			title=article.title,
			content=article.content,
			vector=vector,
		)

		logger.info(f"Статья {article_id} создана и сохранена")
		return {
			"status": True,
			"message": "Статья успешно добавлена в хранилище",
			"id": article_id,
		}

	except Exception as e:
		logger.error(f"Ошибка при создании статьи: {e}", exc_info=True)
		raise HTTPException(
			status_code=500,
			detail=f"Ошибка при создании статьи: {e}"
		)


async def search_articles_logic(query_text: str):
	try:
		query_vector = (await get_embeddings(query_text)).tolist()
		search_result = search_in_qdrant(query_vector)

		results = [
			{
				"id": point.id,
				"title": point.payload.get("title"),
				"content": point.payload.get("content"),
				"score": point.score,
			}
			for point in search_result
		]

		logger.info(f"Поиск завершён успешно: найдено {len(results)} записей")
		return results

	except HTTPException:
		raise
	except Exception as e:
		logger.error(f"Ошибка при поиске статей: {e}", exc_info=True)
		raise HTTPException(status_code=500, detail=f"Ошибка поиска: {e}")
