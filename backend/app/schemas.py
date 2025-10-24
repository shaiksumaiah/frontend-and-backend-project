# schemas.py
# ----------------
# Pydantic schemas for request/response validation
# These are separate from the database models (optional with SQLModel)

from pydantic import BaseModel

# ----------------
# Base schema
# ----------------
class TodoBase(BaseModel):
    """
    Base schema for a Todo item.
    Used for shared fields between create/update schemas.
    """
    title: str  # Task title

# ----------------
# Schema for creating a new todo
# ----------------
class TodoCreate(TodoBase):
    """
    Schema for creating a new todo.
    Inherits title from TodoBase.
    """
    pass

# ----------------
# Schema for updating a todo
# ----------------
class TodoUpdate(TodoBase):
    """
    Schema for updating a todo.
    Includes completed status.
    """
    completed: bool = False  # Default to False

# ----------------
# Schema for returning todo data
# ----------------
class Todo(TodoBase):
    """
    Schema for returning todo data in responses.
    Includes ID and completed status.
    """
    id: int
    completed: bool

    class Config:
        # Enable ORM mode to allow reading data from ORM objects
        orm_mode = True
