import os
from fastapi import APIRouter, Request
from pydantic import BaseModel
from auth import verify_user
from rag_chain import rag_chain
from logger import logger
router = APIRouter(prefix="/chat",tags=["Chatbot"])
class ChatRequest(BaseModel):
    question: str
@router.post("/")
def chat(chat_request: ChatRequest, request: Request):
    user = verify_user(request)
    logger.info(f"{user['username']} asked: {chat_request.question}")
    response = rag_chain.invoke({"input": chat_request.question},config={ "configurable": {"session_id": user["username"]}})
    sources = []
    if "context" in response:
        for doc in response["context"]:
            source = os.path.basename(doc.metadata.get("source", "Unknown"))
            if source not in sources:
                sources.append(source)

    return { "answer": response["answer"], "sources": sources}
       
       
    