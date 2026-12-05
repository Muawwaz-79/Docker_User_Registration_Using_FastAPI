# Docker User Management System — FastAPI + PostgreSQL

## What this project does
A FastAPI REST API to manage users (Create, Read, Update, Delete).
PostgreSQL stores the users. Alembic creates the `users` table.
Docker Compose runs two services: `db` (PostgreSQL 16) and `app` (FastAPI).

## Project structure
```
Docker_User_Registration_Using_FastAPI/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── alembic.ini
├── alembic/
│   ├── env.py
│   └── versions/0001_create_users_table.py
├── app/
│   ├── main.py        # FastAPI app + /users/ endpoints
│   ├── models.py      # User table (SQLAlchemy)
│   ├── schemas.py     # Pydantic request/response models
│   ├── crud.py        # Create / read / update / delete logic
│   └── database.py    # Engine, session, DATABASE_URL
├── tests/
│   └── test_users.py  # pytest tests for all CRUD endpoints
└── .github/workflows/main.yml   # CI: test -> build -> push to Docker Hub
```

## API endpoints
| Method | Endpoint | Purpose |
|---|---|---|
| GET | `/` | Health check |
| POST | `/users/` | Create a user |
| GET | `/users/` | Get all users |
| GET | `/users/{id}` | Get one user by id |
| PUT | `/users/{id}` | Update a user |
| DELETE | `/users/{id}` | Delete a user |

Swagger UI: http://localhost:8000/docs

## User fields
`first_name`, `last_name`, `email`, `phone` (optional).
`id` is the primary key, auto-generated. `email` is unique.

## Run it (Windows, Docker Desktop running)
```powershell
docker --version
docker compose version
docker info
docker compose config
docker compose config --services
docker compose build app
docker compose up -d db
docker compose ps
docker compose exec db pg_isready -U admin -d UserDetails
docker compose run --rm app alembic upgrade head
docker compose up -d
docker compose ps
docker compose logs --tail=100 app
```

## Swagger tasks — use your own name
Add 5 users with first name **Khan** and last name **Muawwaz** (different emails):
1. Khan Muawwaz — khan.muawwaz@example.com
2. Khan Muawwaz — khan.muawwaz2@example.com
3. Khan Muawwaz — khan.muawwaz3@example.com
4. Khan Muawwaz — khan.muawwaz4@example.com
5. Khan Muawwaz — khan.muawwaz5@example.com

Then in Swagger UI (`/docs`):
- `GET /users/` — fetch all users
- `GET /users/{id}` — fetch one user by id
- `PUT /users/{id}` — update one user (for example, change phone)
- `DELETE /users/{id}` — delete one user

Take a screenshot of each step.

## Run tests
```powershell
docker compose up -d --build
docker compose exec app python -m pytest -vv -s -p no:cacheprovider tests/test_users.py
```

## Stop safely
```powershell
docker compose down
```
Do NOT use `docker compose down -v` unless you want to delete all database data.

## GitHub Secrets (for the workflow)
In the GitHub repo go to Settings → Secrets and variables → Actions → New repository secret:
- `DOCKER_USERNAME` = your Docker Hub username
- `DOCKER_PASSWORD` = your Docker Hub Read & Write access token

On push to `main`, GitHub Actions tests the app, builds the image,
and pushes it to Docker Hub as `<username>/user-management-api:latest`.
