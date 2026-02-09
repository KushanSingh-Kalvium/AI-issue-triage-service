from pydantic import BaseModel
from typing import Literal

class IssueCreate(BaseModel):
    title: str
    body: str

class IssueClassification(BaseModel):
    issue_type: Literal["bug", "feature", "docs"]
    confidence: float
