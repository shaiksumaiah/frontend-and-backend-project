# crud.py
# ----------------
# CRUD functions using SQLModel sessions

from sqlmodel import Session, select
from .models import Todo

def get_all_todos(session: Session):
    """Fetch all todos from the database"""
    return session.exec(select(Todo)).all()

def create_todo(session: Session, title: str):
    """Create a new todo"""
    todo = Todo(title=title)
    session.add(todo)
    session.commit()
    session.refresh(todo)  # refresh to get generated ID
    return todo

def update_todo(session: Session, todo_id: int, title: str, completed: bool):
    """Update an existing todo by ID"""
    todo = session.get(Todo, todo_id)
    if not todo:
        return None
    todo.title = title
    todo.completed = completed
    session.add(todo)
    session.commit()
    session.refresh(todo)
    return todo

def delete_todo(session: Session, todo_id: int):
    """Delete a todo by ID"""
    todo = session.get(Todo, todo_id)
    if not todo:
        return None
    session.delete(todo)
    session.commit()
    return todo
