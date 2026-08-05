from contextlib import asynccontextmanager
from fastapi import FastAPI
from chat import router as chat_router
from auth import router as auth_router
from products import router as product_router
from document import router as document_router
from dashboard import router as dashboard_router
from exception_handler import register_exception_handlers
from middleware import log_requests
from cache_service import get_cache_stats
from scheduler import scheduler, generate_dashboard
@asynccontextmanager
async def lifespan(app: FastAPI):
    generate_dashboard()
    scheduler.start()
    yield
    scheduler.shutdown()
app = FastAPI(title="Product API", lifespan=lifespan)
register_exception_handlers(app)
app.middleware("http")(log_requests)
app.include_router(chat_router)
app.include_router(auth_router)
app.include_router(product_router)
app.include_router(document_router)
app.include_router(dashboard_router)
@app.get("/")
def greet():
    return {"message": "Hello, welcome to the first Product API! Done by myself"}
@app.get("/cache/stats")
def cache_statistics():
    return get_cache_stats()