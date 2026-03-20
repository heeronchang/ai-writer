from fastapi import FastAPI
from app.api.generate import router as generate_router

app = FastAPI(title="AI Writing API")

app.include_router(generate_router, prefix="/api/v1")
