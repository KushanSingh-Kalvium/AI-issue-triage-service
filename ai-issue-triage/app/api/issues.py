from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.deps import get_db
from app.models.issue import Issue
from app.models.triage_result import TriageResult
from app.schemas.triage import IssueCreate
from app.services.classifier.factory import get_classifier

router = APIRouter(prefix="/issues", tags=["issues"])

@router.post("/")
def create_issue(payload: IssueCreate, db: Session = Depends(get_db)):
    classifier = get_classifier()

    try:
        # 1. Persist issue (no commit yet)
        issue = Issue(
            title=payload.title,
            body=payload.body
        )
        db.add(issue)
        db.flush()  # ensures issue.id is available

        # 2. Classify issue
        classification = classifier.classify(issue.title, issue.body)

        # 3. Persist triage result
        triage = TriageResult(
            issue_id=issue.id,
            issue_type=classification.issue_type,
            confidence=classification.confidence
        )
        db.add(triage)

        # 4. Atomic commit
        db.commit()
    except Exception:
        db.rollback()
        raise

    # 5. Return structured result
    return {
        "issue_id": issue.id,
        "issue_type": classification.issue_type,
        "confidence": classification.confidence
    }
