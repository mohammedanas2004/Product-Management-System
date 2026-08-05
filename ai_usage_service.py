from datetime import datetime, UTC

from database import ai_usage_collection
from model import AIUsage


def log_ai_usage(
    username: str,
    question: str,
    model: str,
    response_time: float,
    status: str,
    sources: list[str]
):
    usage = AIUsage(
        username=username,
        question=question,
        model=model,
        response_time=response_time,
        status=status,
        sources=sources,
        timestamp=datetime.now(UTC)
    )

    ai_usage_collection.insert_one(
        usage.model_dump()
    )