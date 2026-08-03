from fastapi import HTTPException, Request

from redis_db import redis_client


RATE_LIMIT = 5
WINDOW = 60


def rate_limit(request: Request):
    """
    Allow only RATE_LIMIT requests
    every WINDOW seconds.
    """

    user = request.state.user

    key = f"rate_limit:{user['username']}"

    current = redis_client.incr(key)

    if current == 1:
        redis_client.expire(key, WINDOW)

    if current > RATE_LIMIT:
        ttl = redis_client.ttl(key)

        raise HTTPException(
            status_code=429,
            detail=f"Rate limit exceeded. Try again in {ttl} seconds."
        )