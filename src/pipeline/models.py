from pydantic import BaseModel, Field


class Question(BaseModel):
    text: str = Field(min_length=1)


class Answer(BaseModel):
    question: str
    text: str
    retries: int = Field(default=0, ge=0)
