import json

from redis_db import redis_client
from logger import logger

DEFAULT_TTL = 300

# Statistics
cache_hits = 0
cache_misses = 0


def get_cache(key: str):
    global cache_hits, cache_misses

    data = redis_client.get(key)

    if data:
        cache_hits += 1
        logger.info(f"[CACHE HIT] Key: {key}")
        return json.loads(data)

    cache_misses += 1
    logger.info(f"[CACHE MISS] Key: {key}")
    return None


def set_cache(key: str, value, ttl: int = DEFAULT_TTL):
    redis_client.setex(
        key,
        ttl,
        json.dumps(value)
    )

    logger.info(f"[CACHE STORE] Key: {key} | TTL: {ttl}s")


def delete_cache(*keys):

    for key in keys:

        # Pattern delete
        if "*" in key:

            matching_keys = redis_client.keys(key)

            if matching_keys:
                redis_client.delete(*matching_keys)

                logger.info(
                    f"[CACHE DELETE PATTERN] {key} -> {len(matching_keys)} keys deleted"
                )

        else:

            redis_client.delete(key)

            logger.info(f"[CACHE DELETE] Key: {key}")


def get_cache_stats():

    total = cache_hits + cache_misses

    hit_ratio = 0

    if total != 0:
        hit_ratio = (cache_hits / total) * 100

    return {
        "cache_hits": cache_hits,
        "cache_misses": cache_misses,
        "total_requests": total,
        "hit_ratio": round(hit_ratio, 2)
    }