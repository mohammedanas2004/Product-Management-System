import os
import shutil
from fastapi import APIRouter, UploadFile, File, HTTPException, Request, BackgroundTasks
from dependencies import require_role
from database import documents_collection
from logger import logger
from background_tasks import process_document
from s3_service import upload_file_to_s3, delete_file_from_s3

router = APIRouter(prefix="/documents", tags=["Documents"])

@router.post("/upload")
def upload_document(request: Request,background_tasks: BackgroundTasks,file: UploadFile = File(...)):
    user = require_role(request, ["admin"])
    if documents_collection.find_one({"filename": file.filename}):
        raise HTTPException(status_code=400, detail="Document already uploaded.")
    os.makedirs("uploads", exist_ok=True)
    file_path = os.path.join("uploads", file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    try:
        s3_url = upload_file_to_s3(file_path=file_path, object_name=file.filename)
        logger.info(f"{file.filename} uploaded to Amazon S3")
    except Exception as e:
        if os.path.exists(file_path):
            os.remove(file_path)
        raise HTTPException(status_code=500, detail=f"S3 Upload Failed: {str(e)}")
    background_tasks.add_task(process_document, file_path, file.filename, user["username"], s3_url)
    logger.info(f"{user['username']} started processing '{file.filename}'")
    return {"message": "Document uploaded successfully.","filename": file.filename,"s3_url": s3_url}
@router.get("/")
def get_documents(request: Request):
    require_role(request, ["admin"])
    return list(documents_collection.find({}, {"_id": 0}).sort("uploaded_at", -1))
@router.delete("/{filename}")
def delete_document(filename: str, request: Request):
    user = require_role(request, ["admin"])
    if not documents_collection.find_one({"filename": filename}):
        raise HTTPException(status_code=404, detail="Document not found.")
    try:
        delete_file_from_s3(filename)
        logger.info(f"{filename} deleted from Amazon S3")
    except Exception as e:
        logger.warning(f"Unable to delete from S3: {str(e)}")
    documents_collection.delete_one({"filename": filename})
    file_path = os.path.join("uploads", filename)
    if os.path.exists(file_path):
        os.remove(file_path)
    logger.info(f"{user['username']} deleted document '{filename}'")
    return {"message": "Document deleted successfully."}