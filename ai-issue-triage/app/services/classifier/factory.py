from app.services.classifier.rule_based import HeuristicClassifier
from app.services.classifier.base import IssueClassifier

_classifier: IssueClassifier | None = None

def get_classifier() -> IssueClassifier:
    global _classifier
    if _classifier is None:
        _classifier = HeuristicClassifier()
    return _classifier
