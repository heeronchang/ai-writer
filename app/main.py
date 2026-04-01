import logging
from fastapi import FastAPI, APIRouter
from app.api.auth import router as auth_router
from app.api.generate import router as generate_router

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

app = FastAPI(title="AI Writing API")

api_router = APIRouter(prefix="/api/v1")

api_router.include_router(generate_router)
api_router.include_router(auth_router)

app.include_router(api_router)
