import os

from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# In Docker Compose, DATABASE_URL points to host "db".
# In GitHub Actions CI, it points to localhost test_db.
# Locally without Docker, it falls back to a SQLite file.
DATABASE_URL = os.getenv(
    "DATABASE_URL", "sqlite:///./app.db"
)

connect_args = {}
if DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
