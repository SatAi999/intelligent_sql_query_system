from cachetools import TTLCache
from typing import Optional
import hashlib
import os

CACHE_TTL = int(os.getenv("CACHE_TTL", 300))
cache = TTLCache(maxsize=1000, ttl=CACHE_TTL)

def make_cache_key(user_id: int, question: str) -> str:
    normalized = question.strip().lower()
    key = f"{user_id}:{normalized}"
    return hashlib.sha256(key.encode()).hexdigest()

def get_cache(user_id: int, question: str) -> Optional[dict]:
    key = make_cache_key(user_id, question)
    return cache.get(key)

def set_cache(user_id: int, question: str, value: dict):
    key = make_cache_key(user_id, question)
    cache[key] = value
