import pytest
from unittest.mock import AsyncMock, patch, MagicMock
from fastapi import HTTPException
from types import SimpleNamespace

from src.services.article_service import search_articles_logic


@pytest.mark.asyncio
async def test_search_articles_logic_success():
	query_text = "test query"
	mock_vector = SimpleNamespace(tolist=lambda: [0.1, 0.2, 0.3])

	# Мокаем результаты поиска
	mock_point = MagicMock()
	mock_point.id = "123"
	mock_point.score = 0.95
	mock_point.payload = {"title": "Test Article", "content": "Content"}
	search_results = [mock_point]

	with patch(
			"src.services.article_service.get_embeddings",
			new=AsyncMock(return_value=mock_vector)
			), \
			patch(
				"src.services.article_service.search_in_qdrant",
				return_value=search_results
				) as mock_search, \
			patch("src.services.article_service.logger") as mock_logger:
		results = await search_articles_logic(query_text)

		assert len(results) == 1
		assert results[0]["id"] == "123"
		assert results[0]["title"] == "Test Article"
		assert results[0]["content"] == "Content"
		assert results[0]["score"] == 0.95

		mock_search.assert_called_once_with([0.1, 0.2, 0.3])
		mock_logger.info.assert_called()


@pytest.mark.asyncio
async def test_search_articles_logic_failure():
	query_text = "test query"

	with patch(
			"src.services.article_service.get_embeddings",
			new=AsyncMock(side_effect=Exception("Embedding error"))
			), \
			patch("src.services.article_service.logger") as mock_logger:
		with pytest.raises(HTTPException) as exc_info:
			await search_articles_logic(query_text)

		assert exc_info.value.status_code == 500
		assert "Embedding error" in exc_info.value.detail
		mock_logger.error.assert_called()
