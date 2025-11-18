import json
from redis.exceptions import RedisError

from src.logger import logger


async def get_cached_article(redis, cache_key: str):
    try:
        cached_data = await redis.get(cache_key)
        if cached_data:
            logger.info(f"Кэш найден: {cache_key}")
            return json.loads(cached_data)
        logger.debug(f"Кэш отсутствует: {cache_key}")
        return None
    except RedisError as e:
        logger.warning(f"Ошибка Redis при чтении: {e}")
        return None


async def set_cached_article(redis, cache_key: str, data: dict, expire: int = 3600):
    try:
        await redis.set(cache_key, json.dumps(data), ex=expire)
        logger.debug(f"Кэш обновлён: {cache_key}")
    except RedisError as e:
        logger.warning(f"Ошибка Redis при записи: {e}")
