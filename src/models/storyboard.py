from typing import List

from pydantic import BaseModel

from .scene import Scene


class Storyboard(BaseModel):

    schema_version: str

    scenes: List[Scene]