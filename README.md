# Django + FastAPI + PostgreSQL (Beginner Guide)

This project has two apps that share one PostgreSQL database:
- Django app (port `8000`)
- FastAPI app (port `8001`)

Important:
- Django models use `makemigrations` + `migrate`
- FastAPI models use Alembic: `revision --autogenerate` + `upgrade head`

## 1) First-time setup

```bash
cd /Users/mac/Desktop/djando-fastapi-project
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
docker compose up -d
```

Default DB port is `5433` (to avoid conflict with local `5432`).

## 2) Run Django

```bash
.venv/bin/python manage.py migrate
.venv/bin/python manage.py runserver
```

Open: `http://127.0.0.1:8000/admin/`

## 3) Run FastAPI

Apply FastAPI DB migrations first:

```bash
.venv/bin/alembic upgrade head
```

Start API:

```bash
.venv/bin/python -m uvicorn fastapi_app.main:app --reload --port 8001
```

Open docs: `http://127.0.0.1:8001/docs`

## 4) FastAPI migrations cheat sheet

Create migration from model changes:

```bash
.venv/bin/alembic revision --autogenerate -m "describe your change"
```

Apply latest migration:

```bash
.venv/bin/alembic upgrade head
```

Check current revision:

```bash
.venv/bin/alembic current
```

Rollback one migration:

```bash
.venv/bin/alembic downgrade -1
```

## 5) How to add a NEW FastAPI model (step by step)

Example: create a new `Tag` model.

1. Create a file in `fastapi_app/models/` (example `tag.py`) and define the SQLAlchemy model.
2. Export it in `fastapi_app/models/__init__.py` (this is required so Alembic sees it).
3. Optional but recommended: add schema file in `fastapi_app/schemas/` and API route in `fastapi_app/api/routes/`.
4. Generate migration:

```bash
.venv/bin/alembic revision --autogenerate -m "create tags table"
```

5. Review generated file in `alembic/versions/`.
6. Apply migration:

```bash
.venv/bin/alembic upgrade head
```

7. Verify:

```bash
.venv/bin/alembic current
```

## 6) Django vs FastAPI migration commands

Use Django commands only for Django models:

```bash
.venv/bin/python manage.py makemigrations
.venv/bin/python manage.py migrate
```

Use Alembic commands only for FastAPI models:

```bash
.venv/bin/alembic revision --autogenerate -m "message"
.venv/bin/alembic upgrade head
```

## 7) Current FastAPI endpoints

- `POST /categories`
- `GET /categories`
- `GET /categories/{category_id}`
- `PUT /categories/{category_id}`
- `DELETE /categories/{category_id}`
- `POST /todos`
- `GET /todos`
- `GET /todos/{todo_id}`
- `PUT /todos/{todo_id}`
- `DELETE /todos/{todo_id}`

## 8) Common mistakes

- Running `manage.py makemigrations` for FastAPI model changes.
- Forgetting to export new models in `fastapi_app/models/__init__.py`.
- Generating migration but forgetting `alembic upgrade head`.
- Hitting FastAPI endpoints on Django port `8000`.
