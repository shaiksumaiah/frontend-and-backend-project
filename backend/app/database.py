# database.py
# ----------------
# Database setup using SQLModel (integrates Pydantic + SQLAlchemy)
# Optional: load environment variables from .env

from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()

# Database URL from environment variable or fallback to SQLite
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./todos.db")

# Create engine to connect to the database
engine = create_engine(DATABASE_URL, echo=True)

# Session generator for FastAPI dependency injection
def get_session():
    """
    Yields a database session for FastAPI endpoints.
    Automatically closes after request.
    """
    with Session(engine) as session:
        yield session

# Note: Table creation is done in main.py
