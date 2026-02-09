from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.deps import get_db
from app.models.issue import Issue
from app.models.triage_result import TriageResult
from app.schemas.triage import IssueCreate
from app.services.classifier.factory import get_classifier
from app.services.priority import assign_priority
from app.services.labels import suggest_labels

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

        # 3. Assign priority (rule-based)
        priority_result = assign_priority(
            classification.issue_type,
            issue.title,
            issue.body
        )

        # 4. Suggest labels (deterministic)
        labels = suggest_labels(
            classification.issue_type,
            issue.title,
            issue.body
        )

        # 5. Persist triage result
        triage = TriageResult(
            issue_id=issue.id,
            issue_type=classification.issue_type,
            confidence=classification.confidence,
            priority=priority_result.priority,
            labels=labels
        )
        db.add(triage)

        # 6. Atomic commit
        db.commit()

    except Exception:
        db.rollback()
        raise

    # 7. Return structured response
    return {
        "issue_id": issue.id,
        "issue_type": classification.issue_type,
        "priority": priority_result.priority,
        "labels": labels,
        "confidence": classification.confidence
    }
