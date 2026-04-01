import time

import redis
from app.core.config import settings

r = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    decode_responses=True
)


def rate_limit(user_id, limit=5, window=1):
    key = f"rl:{user_id}:{int(time.time())}"

    count = r.incr(key)
    r.expire(key, window)

    return count <= limit
