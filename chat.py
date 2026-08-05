import os
import time
from fastapi import APIRouter, Request, HTTPException
from pydantic import BaseModel
from auth import verify_user
from rag_chain import rag_chain
from logger import logger
from ai_usage_service import log_ai_usage
router = APIRouter(prefix="/chat", tags=["Chatbot"])
class ChatRequest(BaseModel):
    question: str
@router.post("/")
def chat(chat_request: ChatRequest, request: Request):
    user = verify_user(request)
    logger.info(f"{user['username']} asked: {chat_request.question}")
    start_time = time.perf_counter()
    try:
        response = rag_chain.invoke( {"input": chat_request.question}, config={"configurable": {"session_id": user["username"]}})
        response_time = round(time.perf_counter() - start_time, 3)
        sources = []
        if "context" in response:
            for doc in response["context"]:
                source = os.path.basename(doc.metadata.get("source", "Unknown"))
                if source not in sources:
                    sources.append(source)

        log_ai_usage(username=user["username"],question=chat_request.question,model="mistral-small-latest",response_time=response_time,status="Success",sources=sources)
        logger.info(f"AI responded in {response_time} seconds")
        return {"answer": response["answer"],"sources": sources,"response_time": response_time}
    except Exception as e:
        response_time = round(time.perf_counter() - start_time, 3)
        log_ai_usage(username=user["username"], question=chat_request.question,model="mistral-small-latest", response_time=response_time,status="Failed",sources=[])
        logger.error(f"Chat execution failed: {str(e)}")
        raise HTTPException(status_code=500, detail="An error occurred processing your request.")