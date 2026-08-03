from redis_db import redis_client

redis_client.set("username", "anas")

print(redis_client.get("username"))