from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List, Optional
from pydantic import BaseModel
from datetime import datetime

from backend.app.db import SessionLocal
from backend.app.models.issue import Issue
from backend.app.ml.triage import auto_triage, is_duplicate


router = APIRouter(prefix="/issues", tags=["issues"])

# ---- Dependency to get DB session ----
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# ---- Schemas ----
class IssueCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: Optional[str] = "medium"
    category: Optional[str] = "general"

class IssueSchema(IssueCreate):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True  # allows ORM → Pydantic conversion

# ---- CRUD ROUTES ----

# 1️⃣ GET all issues
@router.get("/", response_model=List[IssueSchema])
def list_issues(db: Session = Depends(get_db)):
    return db.query(Issue).all()


@router.post("/", response_model=IssueSchema)
def create_issue(issue: IssueCreate, db: Session = Depends(get_db)):
    # 1️⃣ Run ML model
    predicted_priority, predicted_category = auto_triage(issue.description or issue.title)

    # 2️⃣ Check for duplicates
    existing = db.query(Issue).all()
    duplicate_id = is_duplicate(issue.description or issue.title, existing)
    if duplicate_id:
        raise HTTPException(
            status_code=409,
            detail=f"Duplicate issue detected (ID: {duplicate_id})"
        )

    # 3️⃣ Create issue with AI labels
    new_issue = Issue(
        title=issue.title,
        description=issue.description,
        priority=predicted_priority,
        category=predicted_category
    )


    db.add(new_issue)
    db.commit()
    db.refresh(new_issue)
    return new_issue


# 3️⃣ GET one issue by ID
@router.post("/", response_model=IssueSchema)
def create_issue(issue: IssueCreate, db: Session = Depends(get_db)):
    try:
        # 1️⃣ Run ML model for AI-based triage
        predicted_priority, predicted_category = auto_triage(issue.description or issue.title)
    except Exception as e:
        print("🚨 Error in auto_triage:", e)
        raise HTTPException(status_code=500, detail=f"Model inference failed: {str(e)}")

    # 2️⃣ Check for duplicates (optional ML similarity)
    existing = db.query(Issue).all()
    try:
        duplicate_id = is_duplicate(issue.title, issue.description, existing)
    except Exception as e:
        print("⚠️ Duplicate check failed:", e)
        duplicate_id = None  # fail silently to not block issue creation

    if duplicate_id:
        raise HTTPException(
            status_code=409,
            detail=f"Duplicate issue detected (ID: {duplicate_id})"
        )

    # 3️⃣ Create issue with AI-predicted labels
    new_issue = Issue(
        title=issue.title,
        description=issue.description,
        priority=predicted_priority,
        category=predicted_category
    )

    # 4️⃣ Save to DB
    db.add(new_issue)
    db.commit()
    db.refresh(new_issue)

    return new_issue


# 5️⃣ DELETE issue
@router.delete("/{issue_id}")
def delete_issue(issue_id: int, db: Session = Depends(get_db)):
    issue = db.query(Issue).filter(Issue.id == issue_id).first()
    if not issue:
        raise HTTPException(status_code=404, detail="Issue not found")

    db.delete(issue)
    db.commit()
    return {"message": f"Issue {issue_id} deleted successfully"}


@router.post("/", response_model=IssueSchema)
def create_issue(issue: IssueCreate, db: Session = Depends(get_db)):
    # 🧠 Use ML auto-triage to predict fields
    predicted_priority, predicted_category = auto_triage(issue.description or issue.title)

    new_issue = Issue(
        title=issue.title,
        description=issue.description,
        priority=predicted_priority,
        category=predicted_category
    )
    db.add(new_issue)
    db.commit()
    db.refresh(new_issue)
    return new_issue
