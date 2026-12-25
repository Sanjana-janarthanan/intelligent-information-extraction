
from pydantic import BaseModel, Field


# Task model
class Task(BaseModel):
    title: str
    completed: bool = False


# Employee extraction model
class EmployeeExtraction(BaseModel):

    name: str | None = None

    company: str | None = None

    role: str | None = None

    joining_year: int | None = None

    skills: list[str] = Field(default_factory=list)
