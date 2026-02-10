from fastapi import APIRouter, Depends, Request
from sqlalchemy.orm import Session

from app.core.dependencies import get_db
from app.core.log_utils import log_info, log_error

from app.models.issue import Issue
from app.models.triage_result import TriageResult
from app.models.issue_embedding import IssueEmbedding

from app.schemas.triage import IssueCreate
from app.services.classifier.factory import get_classifier
from app.services.priority_policy import assign_priority
from app.services.labels import suggest_labels
from app.services.embeddings import embed
from app.services.duplicates import find_duplicates

router = APIRouter(prefix="/issues", tags=["issues"])


@router.post("")
def create_issue(
    payload: IssueCreate,
    request: Request,
    db: Session = Depends(get_db),
):
    rid = request.state.request_id
    classifier = get_classifier()

    log_info("issue received", rid)

    try:
        # 1. Persist issue (no commit yet)
        issue = Issue(
            title=payload.title,
            body=payload.body,
        )
        db.add(issue)
        db.flush()  # ensure issue.id is available

        log_info(f"issue persisted id={issue.id}", rid)

        # 2. Classify issue
        classification = classifier.classify(issue.title, issue.body)
        log_info(
            f"classified issue_type={classification.issue_type}",
            rid,
        )

        # 3. Assign priority (rule-based)
        priority_result = assign_priority(
            classification.issue_type,
            issue.title,
            issue.body,
        )
        log_info(
            f"assigned priority={priority_result.priority}",
            rid,
        )

        # 4. Suggest labels (deterministic)
        labels = suggest_labels(
            classification.issue_type,
            issue.title,
            issue.body,
        )
        log_info(
            f"labels suggested={labels}",
            rid,
        )

        # 5. Persist triage result
        triage = TriageResult(
            issue_id=issue.id,
            issue_type=classification.issue_type,
            confidence=classification.confidence,
            priority=priority_result.priority,
            labels=labels,
        )
        db.add(triage)

        # 6. Generate and store embedding
        text = f"{issue.title} {issue.body}"
        embedding = embed(text)

        issue_embedding = IssueEmbedding(
            issue_id=issue.id,
            embedding=embedding,
        )
        db.add(issue_embedding)
        db.flush()

        log_info("embedding stored", rid)

        # 7. Fetch existing embeddings for duplicate detection
        existing_embeddings = (
            db.query(IssueEmbedding.issue_id, IssueEmbedding.embedding)
            .filter(IssueEmbedding.issue_id != issue.id)
            .all()
        )

        possible_duplicates = find_duplicates(
            embedding,
            [(e.issue_id, e.embedding) for e in existing_embeddings],
        )

        log_info(
            f"duplicates found={possible_duplicates}",
            rid,
        )

        # 8. Atomic commit
        db.commit()

    except Exception as exc:
        db.rollback()
        log_error(f"triage failed: {exc}", rid)
        raise

    # 9. Return structured, machine-usable response
    return {
        "issue_id": issue.id,
        "issue_type": classification.issue_type,
        "priority": priority_result.priority,
        "labels": labels,
        "confidence": {
            "issue_type": classification.confidence
        },
        "possible_duplicates": possible_duplicates,
    }
