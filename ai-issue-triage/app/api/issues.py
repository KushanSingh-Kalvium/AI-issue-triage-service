from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db
from app.models.issue import Issue

router = APIRouter(prefix="/issues", tags=["issues"])

@router.post("/")
def create_issue(payload: dict, db: Session = Depends(get_db)):
    issue = Issue(
        title=payload["title"],
        body=payload["body"]
    )
    db.add(issue)
    db.commit()
    db.refresh(issue)
    return {"id": issue.id}
