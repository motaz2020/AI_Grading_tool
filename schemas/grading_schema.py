from pydantic import BaseModel
from typing import List


class GradingResponse(BaseModel):

    score: int
    max_score: int
    feedback: str
    missing_points: List[str]