"""Pydantic schemas for API request/response validation."""
from pydantic import BaseModel, Field
from typing import Optional, List
from datetime import datetime


# ─── Diagnosis ───────────────────────────────────────────

class DiagnosisRequest(BaseModel):
    """Request schema for crop disease diagnosis."""
    device_id: str = Field(..., description="Unique device identifier")
    crop_type: Optional[str] = Field(None, description="Crop type if known by farmer")
    latitude: Optional[float] = Field(None, description="GPS latitude")
    longitude: Optional[float] = Field(None, description="GPS longitude")
    notes: Optional[str] = Field(None, description="Farmer's notes about the symptoms")


class DiseaseResult(BaseModel):
    """Individual disease prediction result."""
    disease_name: str
    confidence: float = Field(..., ge=0.0, le=1.0)
    crop_type: str
    severity: str  # mild, moderate, severe
    description: str


class DiagnosisResponse(BaseModel):
    """Response schema for crop disease diagnosis."""
    diagnosis_id: int
    top_prediction: DiseaseResult
    alternative_predictions: List[DiseaseResult]
    treatment_available: bool
    confidence_level: str  # high, medium, low
    message: str


# ─── Treatment ───────────────────────────────────────────

class TreatmentStep(BaseModel):
    """Single step in a treatment plan."""
    step_number: int
    action: str
    details: str
    timing: Optional[str] = None
    local_input: Optional[str] = None


class TreatmentResponse(BaseModel):
    """Treatment recommendation response."""
    crop_type: str
    disease_name: str
    severity: str
    description: str
    treatment_steps: List[TreatmentStep]
    local_inputs: List[str]
    prevention_tips: List[str]
    language: str = "en"


# ─── Outbreak ────────────────────────────────────────────

class OutbreakPoint(BaseModel):
    """Single outbreak data point for mapping."""
    latitude: float
    longitude: float
    disease_name: str
    crop_type: str
    report_count: int
    severity: str
    first_reported: datetime
    last_reported: datetime


class OutbreakMapResponse(BaseModel):
    """Outbreak map data response."""
    total_alerts: int
    active_outbreaks: List[OutbreakPoint]
    states_affected: List[str]
    most_common_disease: Optional[str]
    period_start: datetime
    period_end: datetime


# ─── Sync ────────────────────────────────────────────────

class OfflineDiagnosis(BaseModel):
    """Diagnosis record from offline mobile app to sync."""
    local_id: str
    device_id: str
    crop_type: str
    disease_name: str
    confidence_score: float
    latitude: Optional[float] = None
    longitude: Optional[float] = None
    diagnosed_at: datetime
    image_base64: Optional[str] = None


class SyncRequest(BaseModel):
    """Batch sync request from mobile app."""
    device_id: str
    records: List[OfflineDiagnosis]


class SyncResponse(BaseModel):
    """Sync confirmation response."""
    synced_count: int
    failed_count: int
    server_timestamp: datetime
    model_update_available: bool
    latest_model_version: str
