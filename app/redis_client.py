import redis.asyncio as aioredis

from app.config import settings

_redis_client: aioredis.Redis | None = None


async def init_redis() -> None:
    global _redis_client
    _redis_client = await aioredis.from_url(
        settings.REDIS_URL,
        decode_responses=True,
    )


async def close_redis() -> None:
    if _redis_client is not None:
        await _redis_client.aclose()


async def get_redis() -> aioredis.Redis:  # type: ignore[return]
    yield _redis_client
