from uuid import UUID

from pydantic import BaseModel, Field


class Article(BaseModel):
	title: str = Field(description="Название статьи")
	content: str = Field(description="Текст статьи")


class CreateArticleResponse(BaseModel):
	status: bool = Field(description="Статус запроса")
	message: str = Field(description="Информация")
	id: UUID | None = Field(default=None, description="UUID записи")


class GetArticleResponse(Article):
	id: UUID | None = Field(default=None, description="UUID записи")
	vector_length: int = Field(description="Длинна вектора")


class SearchArticleRequest(BaseModel):
	text: str = Field(description="Текст для поиска статьи")


class SearchArticleResponse(Article):
	id: UUID | None = Field(default=None, description="UUID записи")
	score: float = Field("Семантическое сходство")
