from datetime import datetime, UTC
from fastapi import APIRouter, Request, HTTPException
from database import (dashboard_collection, users_collection,products_collection, documents_collection, ai_usage_collection)
from dependencies import require_role
router = APIRouter(prefix="/dashboard", tags=["Dashboard"])
@router.get("/")
def dashboard(request: Request):
    require_role(request, ["admin"])
    stats = dashboard_collection.find_one({}, {"_id": 0})
    if stats is None:
        raise HTTPException(status_code=404, detail="Dashboard statistics not generated yet.")
    return stats
@router.get("/ai/summary")
def ai_summary(request: Request):
    require_role(request, ["admin"])
    total_requests = ai_usage_collection.count_documents({})
    successful_requests = ai_usage_collection.count_documents({"status": "Success"})
    failed_requests = ai_usage_collection.count_documents({"status": "Failed"})
    today = datetime.now(UTC).replace(hour=0, minute=0, second=0, microsecond=0)
    today_requests = ai_usage_collection.count_documents({"timestamp": {"$gte": today}})
    pipeline = [{"$group": {"_id": None, "average": {"$avg": "$response_time"}}}]
    result = list(ai_usage_collection.aggregate(pipeline))
    average_response = round(result[0]["average"], 3) if result else 0
    return {"total_requests": total_requests,"today_requests": today_requests, "successful_requests": successful_requests,"failed_requests": failed_requests, "average_response_time": average_response}
@router.get("/ai/top-users")
def top_users(request: Request):
    require_role(request, ["admin"])
    pipeline = [{"$group": {"_id": "$username", "questions": {"$sum": 1}}},
        {"$sort": {"questions": -1}},
        {"$limit": 10}]
    return list(ai_usage_collection.aggregate(pipeline))
@router.get("/ai/top-documents")
def top_documents(request: Request):
    require_role(request, ["admin"])
    pipeline = [{"$unwind": "$sources"},
        {"$group": {"_id": "$sources", "count": {"$sum": 1}}},
        {"$sort": {"count": -1}}]
    return list(ai_usage_collection.aggregate(pipeline))
@router.get("/ai/history")
def ai_history(request: Request):
    require_role(request, ["admin"])
    return list(ai_usage_collection.find({}, {"_id": 0}).sort("timestamp", -1).limit(20))