from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.api import api_router
from app.core.config import get_settings
import os

settings = get_settings()

app = FastAPI(
    title="FlashBox API",
    description="FlashBox 闪念盒 API",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

os.makedirs(settings.UPLOAD_DIR, exist_ok=True)
app.mount("/uploads", StaticFiles(directory=settings.UPLOAD_DIR), name="uploads")

app.include_router(api_router, prefix="/api")


@app.get("/")
def root():
    return {"message": "Welcome to FlashBox API"}


@app.get("/health")
def health_check():
    return {"status": "healthy"}
