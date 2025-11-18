import json
import uuid

from fastapi import APIRouter, Depends, HTTPException, Request
from redis import RedisError
from redis.asyncio import Redis

from src.clients.qdrant import qdrant
from src.schemas import (
	Article, CreateArticleResponse, GetArticleResponse,
	SearchArticleRequest, SearchArticleResponse,
)
from src.embeddings import get_embeddings
from src.config import Config
from src.logger import logger
from src.services.article_service import (
	create_article_logic,
	get_article_logic, search_articles_logic,
)

router = APIRouter(prefix="/article", tags=["articles"])


def get_redis(request: Request):
	return Redis.from_url(
		"redis://localhost:6379", decode_responses=True
	)


@router.post("/search")
async def search_article(
	query: SearchArticleRequest
) -> list[SearchArticleResponse]:
	results = await search_articles_logic(query.text)
	return [SearchArticleResponse(**r) for r in results]


@router.get("/{article_id}")
async def get_article(
	article_id: str,
	redis=Depends(get_redis)
) -> GetArticleResponse:
	data = await get_article_logic(article_id, redis)
	return GetArticleResponse(**data)


@router.post("/", response_model=CreateArticleResponse)
async def create_article(article: Article) -> CreateArticleResponse:
	result = await create_article_logic(article)
	return CreateArticleResponse(**result)
