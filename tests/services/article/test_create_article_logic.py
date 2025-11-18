import pytest
from unittest.mock import AsyncMock, patch
from fastapi import HTTPException
import uuid
from types import SimpleNamespace

from src.schemas import Article
from src.services.article_service import create_article_logic


@pytest.mark.asyncio
async def test_create_article_logic_success():
	article = Article(title="Test", content="Some content")
	# Мокаем объект с методом tolist()
	mock_vector = SimpleNamespace(tolist=lambda: [0.1, 0.2, 0.3])

	with patch(
			"src.services.article_service.get_embeddings",
			new=AsyncMock(return_value=mock_vector)
			), \
			patch(
				"src.services.article_service.create_article_to_qdrant"
				) as mock_create, \
			patch("src.services.article_service.logger") as mock_logger:
		result = await create_article_logic(article)

		assert result["status"] is True
		assert result["message"] == "Статья успешно добавлена в хранилище"
		assert isinstance(result["id"], uuid.UUID)

		mock_create.assert_called_once_with(
			article_id=result["id"],
			title=article.title,
			content=article.content,
			vector=[0.1, 0.2, 0.3],
		)
		mock_logger.info.assert_called()


@pytest.mark.asyncio
async def test_create_article_logic_failure():
	article = Article(title="Test", content="Some content")

	with patch(
			"src.services.article_service.get_embeddings",
			new=AsyncMock(side_effect=Exception("Embedding error"))
			), \
			patch("src.services.article_service.logger") as mock_logger:
		with pytest.raises(HTTPException) as exc_info:
			await create_article_logic(article)

		assert exc_info.value.status_code == 500
		assert "Embedding error" in exc_info.value.detail
		mock_logger.error.assert_called()
