import os

import redis
from fastapi import APIRouter

router = APIRouter(prefix="/cache", tags=["cache"])


def get_redis() -> redis.Redis:
    return redis.Redis.from_url(os.environ.get("REDIS_URL", "redis://localhost:6379/0"))


@router.get("/health")
def cache_health() -> dict[str, bool]:
    try:
        return {"ok": bool(get_redis().ping())}
    except redis.RedisError:
        return {"ok": False}
