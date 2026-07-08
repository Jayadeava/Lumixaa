from pydantic import BaseModel


class Scene(BaseModel):
    id: int
    start: int
    end: int

    description: str
    emotion: str