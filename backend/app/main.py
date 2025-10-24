# main.py
# ----------------
# FastAPI main file with endpoints and CORS

from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, SQLModel
from fastapi.middleware.cors import CORSMiddleware

from . import crud, models
from .database import engine, get_session

# Initialize FastAPI app
app = FastAPI(title="React-FastAPI Todo App")

# Enable CORS for React frontend (running on localhost:3000)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # React URL
    allow_methods=["*"],
    allow_headers=["*"]
)

# Create database tables
SQLModel.metadata.create_all(engine)

# ----------------
# ROUTES
# ----------------

@app.get("/todos")
def read_todos(session: Session = Depends(get_session)):
    """Get all todos"""
    return crud.get_all_todos(session)

@app.post("/todos")
def create_todo(todo: dict, session: Session = Depends(get_session)):
    """Create a new todo
    Expected JSON: {"title": "Task title"}
    """
    if "title" not in todo or not todo["title"]:
        raise HTTPException(status_code=400, detail="Title is required")
    return crud.create_todo(session, todo["title"])

@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: dict, session: Session = Depends(get_session)):
    """Update todo by ID
    Expected JSON: {"title": "New title", "completed": true/false}
    """
    updated = crud.update_todo(
        session,
        todo_id,
        todo.get("title", ""),
        todo.get("completed", False)
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Todo not found")
    return updated

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, session: Session = Depends(get_session)):
    """Delete todo by ID"""
    deleted = crud.delete_todo(session, todo_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Todo not found")
    return deleted
