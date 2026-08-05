from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, UTC
from database import (users_collection,products_collection,documents_collection,dashboard_collection)
from logger import logger
def generate_dashboard():
    logger.info("Generating dashboard statistics...")
    try:
        stats = { "total_users": users_collection.count_documents({}),"total_products": products_collection.count_documents({}),"total_documents": documents_collection.count_documents({}), "generated_at": datetime.now(UTC)}
        dashboard_collection.replace_one({},stats,upsert=True)
        logger.info("Dashboard statistics updated successfully.")
    except Exception as e:
        logger.error(f"Dashboard scheduler failed: {str(e)}")
scheduler = BackgroundScheduler(timezone="UTC")
scheduler.add_job( generate_dashboard,trigger="interval",minutes=5, id="dashboard_scheduler", replace_existing=True)
   
    
    
   
   
