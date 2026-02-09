from pydantic import BaseModel
from typing import Literal, List

class PriorityResult(BaseModel):
    priority: Literal["low", "medium", "high"]
    reasons: List[str]
