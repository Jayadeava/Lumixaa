from pydantic import BaseModel
from typing import List


class SceneValidation(BaseModel):

    scene: int

    score: float

    strengths: List[str]

    issues: List[str]

    suggestions: List[str]


class ValidationReport(BaseModel):

    overall_score: float

    overall_comments: List[str]

    scenes: List[SceneValidation]