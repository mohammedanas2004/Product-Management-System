from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException,
    Request,
    BackgroundTasks
)

import os
import shutil

from dependencies import require_role
from database import documents_collection
from logger import logger
from background_tasks import process_document

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
def upload_document(
    request: Request,
    background_tasks: BackgroundTasks,
    file: UploadFile = File(...)
):
    user = require_role(request, ["admin"])

    existing = documents_collection.find_one(
        {"filename": file.filename}
    )

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Document already uploaded."
        )

    os.makedirs("uploads", exist_ok=True)

    file_path = os.path.join(
        "uploads",
        file.filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    background_tasks.add_task(
        process_document,
        file_path,
        file.filename,
        user["username"]
    )

    logger.info(
        f"{user['username']} started uploading '{file.filename}'"
    )

    return {
        "message": "Document upload started successfully.",
        "filename": file.filename
    }


@router.get("/")
def get_documents(request: Request):
    require_role(request, ["admin"])

    documents = list(
        documents_collection.find(
            {},
            {"_id": 0}
        ).sort("uploaded_at", -1)
    )

    return documents


@router.delete("/{filename}")
def delete_document(
    filename: str,
    request: Request
):
    user = require_role(request, ["admin"])

    document = documents_collection.find_one(
        {"filename": filename}
    )

    if document is None:
        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    documents_collection.delete_one(
        {"filename": filename}
    )

    file_path = os.path.join(
        "uploads",
        filename
    )

    if os.path.exists(file_path):
        os.remove(file_path)

    logger.info(
        f"{user['username']} deleted document '{filename}'"
    )

    return {
        "message": "Document deleted successfully."
    }