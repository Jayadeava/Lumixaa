from typing import Optional

from pydantic import BaseModel

from .storyboard import Storyboard
from .validation_report import ValidationReport


class Project(BaseModel):

    title: str

    lyrics: str

    storyboard: Optional[Storyboard] = None

    validation: Optional[ValidationReport] = None