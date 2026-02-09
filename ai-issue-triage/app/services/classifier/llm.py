from app.services.classifier.base import IssueClassifier
from app.schemas.triage import IssueClassification

class LLMClassifier(IssueClassifier):
    def classify(self, title: str, body: str) -> IssueClassification:
        raise NotImplementedError("LLM classifier not implemented")
