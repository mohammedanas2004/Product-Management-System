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