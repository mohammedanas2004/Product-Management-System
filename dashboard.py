from fastapi import APIRouter, Request, HTTPException

from database import dashboard_collection
from dependencies import require_role

router = APIRouter(
    prefix="/dashboard",
    tags=["Dashboard"]
)


@router.get("/")
def dashboard(request: Request):

    require_role(request, ["admin"])

    stats = dashboard_collection.find_one(
        {},
        {"_id": 0}
    )

    if stats is None:
        raise HTTPException(
            status_code=404,
            detail="Dashboard statistics not generated yet."
        )

    return stats