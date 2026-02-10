from app.schemas.triage import IssueClassification
from app.services.classifier.base import IssueClassifier

BUG_KEYWORDS = ["crash", "error", "exception", "bug", "fail"]
FEATURE_KEYWORDS = ["feature", "enhancement", "request", "add"]
DOCS_KEYWORDS = ["docs", "documentation", "readme", "typo"]

class HeuristicClassifier(IssueClassifier):
    def classify(self, title: str, body: str) -> IssueClassification:
        text = f"{title} {body}".lower()

        if any(k in text for k in BUG_KEYWORDS):
            return IssueClassification(issue_type="bug", confidence=0.9)

        if any(k in text for k in FEATURE_KEYWORDS):
            return IssueClassification(issue_type="feature", confidence=0.8)

        if any(k in text for k in DOCS_KEYWORDS):
            return IssueClassification(issue_type="docs", confidence=0.8)

        return IssueClassification(issue_type="feature", confidence=0.5)
