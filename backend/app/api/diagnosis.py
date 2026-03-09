"""Diagnosis API endpoints."""
from fastapi import APIRouter, UploadFile, File, Form, Depends, HTTPException, Request
from typing import Optional

from app.schemas.schemas import DiagnosisResponse, DiseaseResult
from app.core.config import settings

router = APIRouter()


@router.post("/analyze", response_model=DiagnosisResponse)
async def analyze_crop_image(
    request: Request,
    image: UploadFile = File(..., description="Photo of affected crop/leaf"),
    crop_type: Optional[str] = Form(None, description="Crop type if known"),
    device_id: str = Form(..., description="Unique device identifier"),
    latitude: Optional[float] = Form(None),
    longitude: Optional[float] = Form(None),
):
    """
    Analyze a crop image for disease diagnosis.

    Upload a photo of an affected crop leaf or plant, and the AI model
    will identify the most likely disease and provide confidence scores.
    """
    # Validate file type
    if image.content_type not in ["image/jpeg", "image/png", "image/webp"]:
        raise HTTPException(status_code=400, detail="Only JPEG, PNG, and WebP images are accepted")

    # Validate file size
    contents = await image.read()
    if len(contents) > settings.MAX_IMAGE_SIZE_MB * 1024 * 1024:
        raise HTTPException(status_code=400, detail=f"Image exceeds {settings.MAX_IMAGE_SIZE_MB}MB limit")

    # Run ML inference
    model_manager = request.app.state.model_manager
    predictions = await model_manager.predict(contents, crop_type)

    if not predictions:
        raise HTTPException(status_code=422, detail="Could not classify this image. Please try a clearer photo.")

    top = predictions[0]
    alternatives = predictions[1:3] if len(predictions) > 1 else []

    # Determine confidence level
    confidence_level = "high" if top["confidence"] >= 0.80 else "medium" if top["confidence"] >= 0.65 else "low"

    # Determine severity based on confidence and disease type
    severity = "moderate"  # Default; would be refined with more model outputs

    return DiagnosisResponse(
        diagnosis_id=1,  # TODO: persist to DB and return real ID
        top_prediction=DiseaseResult(
            disease_name=top["disease_name"],
            confidence=round(top["confidence"], 3),
            crop_type=top["crop_type"],
            severity=severity,
            description=f"Detected {top['disease_name']} on {top['crop_type']} with {confidence_level} confidence.",
        ),
        alternative_predictions=[
            DiseaseResult(
                disease_name=alt["disease_name"],
                confidence=round(alt["confidence"], 3),
                crop_type=alt["crop_type"],
                severity="mild",
                description=f"Possible {alt['disease_name']}",
            )
            for alt in alternatives
        ],
        treatment_available=True,
        confidence_level=confidence_level,
        message=f"Analysis complete. {confidence_level.capitalize()} confidence diagnosis.",
    )


@router.get("/history/{device_id}")
async def get_diagnosis_history(device_id: str, limit: int = 20):
    """Get diagnosis history for a specific device."""
    # TODO: Query from database
    return {"device_id": device_id, "records": [], "total": 0}
