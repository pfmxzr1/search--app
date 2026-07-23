from typing import List

from pydantic import BaseModel, Field


class Question(BaseModel):
    id: int
    title: str
    content: str
    answer: str
    tags: List[str] = Field(default_factory=list)
