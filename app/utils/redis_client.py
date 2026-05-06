import time

import redis
from app.core.config import settings

r = redis.Redis(
    host=settings.REDIS_HOST,
    port=settings.REDIS_PORT,
    db=settings.REDIS_DB,
    decode_responses=True
)


async def rate_limit(user_id, limit=5, window=1):
    key = f"rl:{user_id}"
    now = time.time()
    window_start = now - window

    # 使用有序集合存储时间戳
    r.zremrangebyscore(key, 0, window_start)  # 移除窗口外的记录
    r.zadd(key, {str(now): now})  # 添加当前请求
    r.expire(key, window)  # 设置过期时间

    count = await r.zcard(key)  # 窗口内请求数
    return count <= limit 
