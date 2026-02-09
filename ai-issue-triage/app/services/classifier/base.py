from abc import ABC, abstractmethod
from app.schemas.triage import IssueClassification

class IssueClassifier(ABC):
    @abstractmethod
    def classify(self, title: str, body: str) -> IssueClassification:
        pass
