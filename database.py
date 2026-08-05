from pymongo import MongoClient
from config import MONGODB_URI, DATABASE_NAME
client = MongoClient(MONGODB_URI)
db = client[DATABASE_NAME]
users_collection = db["users"]
products_collection = db["products"]
documents_collection = db["documents"]
dashboard_collection = db["dashboard"]
users_collection.create_index("username", unique=True)
products_collection.create_index("id", unique=True)
documents_collection.create_index("filename",unique=True)
dashboard_collection.create_index("dashboard",unique=True)
ai_usage_collection = db["ai_usage"]
    
