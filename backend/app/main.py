"""
AI Crop Doctor - Backend API
FastAPI application for crop disease diagnosis, outbreak mapping, and treatment recommendations.
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from app.core.config import settings
from app.api import diagnosis, outbreak, treatment, health, sync
from app.core.database import engine, Base
from app.ml.model_manager import ModelManager


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application startup and shutdown events."""
    # Startup: Load ML models
    model_manager = ModelManager()
    await model_manager.load_models()
    app.state.model_manager = model_manager
    print(f"✅ AI Crop Doctor API started | Models loaded: {model_manager.loaded_models}")
    yield
    # Shutdown: Cleanup
    print("🔄 Shutting down AI Crop Doctor API...")


app = FastAPI(
    title="AI Crop Doctor API",
    description=(
        "Backend API for AI-powered crop disease diagnosis. "
        "Provides disease classification, treatment recommendations, "
        "and outbreak mapping for Nigerian smallholder farmers."
    ),
    version="0.1.0",
    lifespan=lifespan,
)

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers
app.include_router(health.router, tags=["Health"])
app.include_router(diagnosis.router, prefix="/api/v1/diagnosis", tags=["Diagnosis"])
app.include_router(treatment.router, prefix="/api/v1/treatment", tags=["Treatment"])
app.include_router(outbreak.router, prefix="/api/v1/outbreak", tags=["Outbreak Mapping"])
app.include_router(sync.router, prefix="/api/v1/sync", tags=["Data Sync"])


@app.get("/")
async def root():
    return {
        "name": "AI Crop Doctor API",
        "version": "0.1.0",
        "status": "running",
        "docs": "/docs",
    }
