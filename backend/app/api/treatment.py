"""Treatment API endpoints."""
from fastapi import APIRouter, HTTPException
from typing import Optional

from app.schemas.schemas import TreatmentResponse, TreatmentStep

router = APIRouter()

# In-memory treatment database (will move to DB)
TREATMENT_DB = {
    ("cassava", "Cassava Mosaic Disease"): {
        "severity": "severe",
        "description": "Cassava Mosaic Disease (CMD) is caused by geminiviruses transmitted by whiteflies. Infected plants show yellow/green mosaic patterns on leaves, leaf distortion, and stunted growth.",
        "treatment_steps": [
            {"step_number": 1, "action": "Remove infected plants", "details": "Uproot and burn all plants showing mosaic symptoms to prevent spread to healthy plants.", "timing": "Immediately upon detection"},
            {"step_number": 2, "action": "Control whitefly vectors", "details": "Apply neem oil spray (50ml neem oil + 10L water + small amount of soap) to remaining plants.", "timing": "Every 7-10 days", "local_input": "Neem oil (available at local agro-dealers)"},
            {"step_number": 3, "action": "Plant resistant varieties", "details": "Replace with CMD-resistant varieties such as TME 419, IITA TMS 30572, or NR 8082 available from IITA or state ADPs.", "timing": "Next planting season", "local_input": "Resistant cassava stems from IITA/ADP"},
            {"step_number": 4, "action": "Use clean planting material", "details": "Source stems only from certified disease-free mother plants. Never use stems from infected fields.", "timing": "At planting"},
        ],
        "local_inputs": ["Neem oil", "CMD-resistant cassava stems (TME 419)", "Soap for spray mix"],
        "prevention_tips": [
            "Always source planting material from certified disease-free sources",
            "Maintain field hygiene by removing volunteer cassava plants",
            "Practice crop rotation with non-host crops",
            "Control whitefly populations with neem-based sprays",
            "Plant resistant varieties recommended by IITA for your zone",
        ],
    },
    ("maize", "Fall Armyworm Damage"): {
        "severity": "severe",
        "description": "Fall Armyworm (Spodoptera frugiperda) is an invasive pest that feeds on maize leaves, tassels, and developing cobs. Larvae cause windowpane damage on young leaves and bore into cobs.",
        "treatment_steps": [
            {"step_number": 1, "action": "Scout and handpick early", "details": "Check whorl of young maize plants early morning. Handpick and crush visible larvae. Look for fresh frass (sawdust-like droppings).", "timing": "Daily during early infestation"},
            {"step_number": 2, "action": "Apply botanical pesticide", "details": "Mix crushed neem seeds (500g) in 10L water, soak overnight, filter and spray into plant whorls.", "timing": "Every 5-7 days", "local_input": "Neem seeds (available locally)"},
            {"step_number": 3, "action": "Apply sand + ash mixture", "details": "Mix fine sand with wood ash (1:1 ratio) and sprinkle into the whorl of affected plants. This suffocates small larvae.", "timing": "Early morning when dew is present", "local_input": "Wood ash and fine sand"},
            {"step_number": 4, "action": "Biological control", "details": "Encourage natural enemies: do not kill wasps, ladybirds, or ground beetles. These are natural predators of fall armyworm.", "timing": "Ongoing"},
        ],
        "local_inputs": ["Neem seeds", "Wood ash", "Fine sand", "Soap for spray mix"],
        "prevention_tips": [
            "Plant early in the season to avoid peak armyworm pressure",
            "Practice intercropping with legumes (cowpea, groundnut) to confuse pests",
            "Maintain field borders with repellent plants like Desmodium (push-pull strategy)",
            "Destroy crop residues after harvest to eliminate overwintering sites",
            "Report outbreaks early to your local extension agent",
        ],
    },
}


@router.get("/{crop_type}/{disease_name}", response_model=TreatmentResponse)
async def get_treatment(crop_type: str, disease_name: str, language: str = "en"):
    """
    Get treatment recommendations for a specific crop-disease combination.

    Supports multiple languages: en (English), yo (Yoruba), ha (Hausa),
    ig (Igbo), pcm (Pidgin English).
    """
    key = (crop_type.lower(), disease_name)
    treatment = TREATMENT_DB.get(key)

    if not treatment:
        raise HTTPException(
            status_code=404,
            detail=f"No treatment guide found for {disease_name} on {crop_type}. "
                   f"Our database is expanding. Please check back soon.",
        )

    return TreatmentResponse(
        crop_type=crop_type,
        disease_name=disease_name,
        severity=treatment["severity"],
        description=treatment["description"],
        treatment_steps=[TreatmentStep(**step) for step in treatment["treatment_steps"]],
        local_inputs=treatment["local_inputs"],
        prevention_tips=treatment["prevention_tips"],
        language=language,
    )


@router.get("/crops")
async def list_supported_crops():
    """List all crops with available treatment guides."""
    crops = {}
    for (crop, disease), data in TREATMENT_DB.items():
        if crop not in crops:
            crops[crop] = []
        crops[crop].append({"disease": disease, "severity": data["severity"]})
    return {"crops": crops, "total_guides": len(TREATMENT_DB)}
