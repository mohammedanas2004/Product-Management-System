from datetime import datetime, UTC
import os
from langchain_utils import upload_document_to_qdrant
from database import documents_collection
from model import Document
from logger import logger
def process_document(file_path: str,filename: str, uploaded_by: str,s3_url: str):
    logger.info(f"Started processing '{filename}'")
    chunks = upload_document_to_qdrant(file_path)
    document = Document( filename=filename,uploaded_by=uploaded_by, uploaded_at=datetime.now(UTC),chunks=chunks,s3_url=s3_url)
    documents_collection.insert_one(document.model_dump())
    logger.info(f"Finished processing '{filename}'")
    if os.path.exists(file_path):
        os.remove(file_path)
        logger.info(f"Deleted local file '{filename}'")