import pytest
from unittest.mock import AsyncMock, patch
from src.services.article_service import get_article_logic


@pytest.mark.asyncio
async def test_get_article_logic_from_cache():
	article_id = "123"
	redis_mock = AsyncMock()
	cached_article = {"id": article_id, "title": "Test Article"}

	with patch(
			"src.services.article_service.get_cached_article",
			new=AsyncMock(return_value=cached_article)
			), \
			patch(
				"src.services.article_service.retrieve_article_from_qdrant"
				) as mock_qdrant, \
			patch(
				"src.services.article_service.set_cached_article"
				) as mock_set_cache:
		result = await get_article_logic(article_id, redis_mock)

		assert result == cached_article
		mock_qdrant.assert_not_called()
		mock_set_cache.assert_not_called()


@pytest.mark.asyncio
async def test_get_article_logic_from_qdrant_and_cache_it():
	article_id = "456"
	redis_mock = AsyncMock()
	qdrant_article = {"id": article_id, "title": "Qdrant Article"}

	with patch(
			"src.services.article_service.get_cached_article",
			new=AsyncMock(return_value=None)
			), \
			patch(
				"src.services.article_service.retrieve_article_from_qdrant",
				return_value=qdrant_article
				) as mock_qdrant, \
			patch(
				"src.services.article_service.set_cached_article",
				new=AsyncMock()
				) as mock_set_cache:
		result = await get_article_logic(article_id, redis_mock)

		assert result == qdrant_article
		mock_qdrant.assert_called_once_with(article_id)
		mock_set_cache.assert_awaited_once_with(
			redis_mock, f"article:{article_id}", qdrant_article
			)
