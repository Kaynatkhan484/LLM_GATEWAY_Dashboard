import redis
import json
from config.settings import settings

r = redis.Redis.from_url(settings.REDIS_URL)

def cache_set(key: str, value: dict):
    r.set(key, json.dumps(value), ex=settings.CACHE_TTL_SECONDS)

def cache_get(key: str):
    val = r.get(key)
    if val:
        return json.loads(val)
    return None
