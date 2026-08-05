from pydantic import BaseModel
from datetime import datetime
class Product(BaseModel):
      id: int
      name: str
      price: float
      quantity: int
class Document(BaseModel):
    filename: str
    uploaded_by: str
    uploaded_at: datetime
    chunks: int
    s3_url: str | None = None

class AIUsage(BaseModel):
    username: str
    question: str
    model: str
    response_time: float
    status: str
    sources: list[str]
    timestamp: datetime