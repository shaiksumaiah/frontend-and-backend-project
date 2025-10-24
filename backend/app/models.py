# models.py
# ----------------
# SQLModel-based Todo model
# Combines DB mapping + validation

from sqlmodel import SQLModel, Field

class Todo(SQLModel, table=True):
    """
    Represents a single Todo item.
    Fields:
    - id: primary key, auto-increment
    - title: task title
    - completed: status of task
    """
    id: int | None = Field(default=None, primary_key=True)
    title: str
    completed: bool = False
