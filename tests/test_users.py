import os

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.database import Base, get_db
from app.main import app

# In CI, DATABASE_URL is postgres test_db.
# Locally, fall back to a separate SQLite test file.
TEST_DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./test.db")

connect_args = {}
if TEST_DATABASE_URL.startswith("sqlite"):
    connect_args = {"check_same_thread": False}

engine = create_engine(TEST_DATABASE_URL, connect_args=connect_args)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.drop_all(bind=engine)
Base.metadata.create_all(bind=engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


def test_create_user():
    response = client.post(
        "/users/",
        json={
            "first_name": "Khan",
            "last_name": "Muawwaz",
            "email": "khan.muawwaz@example.com",
            "phone": "9876543210",
        },
    )
    assert response.status_code == 201
    data = response.json()
    assert data["first_name"] == "Khan"
    assert data["email"] == "khan.muawwaz@example.com"
    assert "id" in data


def test_read_users():
    response = client.get("/users/")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) >= 1


def test_read_user_by_id():
    created = client.post(
        "/users/",
        json={
            "first_name": "Khan",
            "last_name": "Muawwaz",
            "email": "khan2@example.com",
        },
    )
    user_id = created.json()["id"]
    response = client.get(f"/users/{user_id}")
    assert response.status_code == 200
    assert response.json()["id"] == user_id


def test_update_user():
    created = client.post(
        "/users/",
        json={
            "first_name": "Khan",
            "last_name": "Muawwaz",
            "email": "khan3@example.com",
        },
    )
    user_id = created.json()["id"]
    response = client.put(f"/users/{user_id}", json={"phone": "9999999999"})
    assert response.status_code == 200
    assert response.json()["phone"] == "9999999999"


def test_delete_user():
    created = client.post(
        "/users/",
        json={
            "first_name": "Khan",
            "last_name": "Muawwaz",
            "email": "khan4@example.com",
        },
    )
    user_id = created.json()["id"]
    response = client.delete(f"/users/{user_id}")
    assert response.status_code == 200
    assert client.get(f"/users/{user_id}").status_code == 404


def test_read_missing_user_returns_404():
    assert client.get("/users/999999").status_code == 404
