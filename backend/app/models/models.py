"""SQLAlchemy database models for AI Crop Doctor."""
from sqlalchemy import Column, Integer, String, Float, DateTime, Text, Boolean, JSON
from sqlalchemy.sql import func

from app.core.database import Base


class DiagnosisRecord(Base):
    """Individual crop disease diagnosis record."""
    __tablename__ = "diagnosis_records"

    id = Column(Integer, primary_key=True, index=True)
    device_id = Column(String(64), index=True, nullable=False)
    crop_type = Column(String(50), nullable=False, index=True)
    disease_name = Column(String(100), nullable=False, index=True)
    confidence_score = Column(Float, nullable=False)
    image_path = Column(String(255), nullable=True)
    latitude = Column(Float, nullable=True)
    longitude = Column(Float, nullable=True)
    state = Column(String(50), nullable=True, index=True)
    lga = Column(String(100), nullable=True)  # Local Government Area
    notes = Column(Text, nullable=True)
    is_confirmed = Column(Boolean, default=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    synced_at = Column(DateTime(timezone=True), nullable=True)


class TreatmentGuide(Base):
    """Treatment recommendation for a specific crop-disease combination."""
    __tablename__ = "treatment_guides"

    id = Column(Integer, primary_key=True, index=True)
    crop_type = Column(String(50), nullable=False, index=True)
    disease_name = Column(String(100), nullable=False, index=True)
    severity = Column(String(20), nullable=False)  # mild, moderate, severe
    description_en = Column(Text, nullable=False)
    description_yo = Column(Text, nullable=True)   # Yoruba
    description_ha = Column(Text, nullable=True)   # Hausa
    description_ig = Column(Text, nullable=True)   # Igbo
    description_pcm = Column(Text, nullable=True)  # Pidgin English
    treatment_steps = Column(JSON, nullable=False)  # List of treatment steps
    local_inputs = Column(JSON, nullable=True)      # Locally available treatment inputs
    prevention_tips = Column(JSON, nullable=True)
    image_url = Column(String(255), nullable=True)
    updated_at = Column(DateTime(timezone=True), server_default=func.now())


class OutbreakAlert(Base):
    """Aggregated outbreak alert when disease reports cluster geographically."""
    __tablename__ = "outbreak_alerts"

    id = Column(Integer, primary_key=True, index=True)
    disease_name = Column(String(100), nullable=False, index=True)
    crop_type = Column(String(50), nullable=False)
    center_lat = Column(Float, nullable=False)
    center_lng = Column(Float, nullable=False)
    radius_km = Column(Float, nullable=False)
    report_count = Column(Integer, nullable=False)
    state = Column(String(50), nullable=True, index=True)
    severity_level = Column(String(20), nullable=False)  # low, medium, high, critical
    is_active = Column(Boolean, default=True)
    first_reported = Column(DateTime(timezone=True), nullable=False)
    last_reported = Column(DateTime(timezone=True), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())


class CropDisease(Base):
    """Reference table of all supported crop-disease combinations."""
    __tablename__ = "crop_diseases"

    id = Column(Integer, primary_key=True, index=True)
    crop_type = Column(String(50), nullable=False, index=True)
    disease_name = Column(String(100), nullable=False)
    disease_type = Column(String(50), nullable=False)  # fungal, bacterial, viral, pest, nutrient
    class_index = Column(Integer, nullable=False)  # Model output class index
    scientific_name = Column(String(200), nullable=True)
    common_symptoms = Column(JSON, nullable=True)
    is_active = Column(Boolean, default=True)
