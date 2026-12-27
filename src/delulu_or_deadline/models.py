"""Pydantic models for task extraction."""

from pydantic import BaseModel

class Task(BaseModel):
    title: str
    deadline: str|None = None


class TaskExtraction(BaseModel):
    tasks : list[Task]
