"""Health check endpoint."""
from fastapi import APIRouter

router = APIRouter()


@router.get("/health")
async def health_check():
    """API health check endpoint."""
    return {"status": "healthy", "service": "ai-crop-doctor-api", "version": "0.1.0"}
