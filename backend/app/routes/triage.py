from fastapi import APIRouter
from pydantic import BaseModel
from backend.app.ml.triage import auto_triage, is_duplicate

router = APIRouter(prefix="/triage", tags=["ML Triage"])

class BugRequest(BaseModel):
    title: str
    description: str

@router.post("/predict")
def predict_triage(request: BugRequest):
    """Predict issue priority and category."""
    text = f"{request.title} {request.description}"
    priority, category = auto_triage(text)
    return {
        "predicted_priority": priority,
        "predicted_category": category
    }

@router.post("/duplicate")
def check_duplicate(request: BugRequest):
    """Check if an issue is a duplicate."""
    sample_existing = [
        type("Issue", (), {"id": 1, "title": "Server crash when uploading files", "description": "App crashes"}),
        type("Issue", (), {"id": 2, "title": "UI button not working", "description": "Clicking save doesn’t respond"}),
    ]
    dup_id = is_duplicate(f"{request.title} {request.description}", sample_existing)
    return {"duplicate_id": dup_id}
