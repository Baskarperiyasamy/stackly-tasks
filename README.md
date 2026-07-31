# FastAPI Backend — Initial Project Setup

Stack: FastAPI, MySQL, SQLAlchemy, Alembic, Pydantic, JWT Authentication.

## 1. Prerequisites

- Python 3.10+ installed
- MySQL Server installed and running
- VS Code (or any editor)

## 2. Extract and open the project

Unzip `fastapi_app.zip` and open the `fastapi_app` folder in VS Code.

## 3. Create a virtual environment

```
python -m venv .venv
```

Activate it:

- **Windows PowerShell**: `.\.venv\Scripts\Activate.ps1` (run this from *inside* the `fastapi_app` folder — not `activate`, that's the cmd.exe version, and PowerShell needs the `.ps1` script). If you get a message about scripts being disabled, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once, then retry.
- **Windows cmd.exe**: `.venv\Scripts\activate.bat`
- **macOS/Linux**: `source .venv/bin/activate`

Once active, your prompt shows `(.venv)` at the start. Confirm with `pip install -r requirements.txt` — if it says "Defaulting to user installation", the venv did **not** activate; redo this step before continuing.

## 4. Install dependencies

```
pip install -r requirements.txt
```

## 5. Create the MySQL database

Open MySQL (Workbench, CLI, or any client) and run:

```sql
CREATE DATABASE fastapi_db;
```

## 6. Configure environment variables

Open `.env` and update the values to match your local MySQL setup:

```
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_HOST=127.0.0.1
DB_PORT=3306
DB_NAME=fastapi_db

SECRET_KEY=replace_with_a_long_random_string
```

Do not commit `.env` with real secrets to a shared repository — `.env.example` is provided as the template for teammates.

## 7. Verify the database connection

```
python -c "from core.database import engine; conn = engine.connect(); print('Connected:', conn); conn.close()"
```

You should see a `Connected: ...` message with no errors.

## 8. Run Alembic migrations

Generate the first migration from the models:

```
alembic revision --autogenerate -m "create users table"
```

Apply it:

```
alembic upgrade head
```

This creates the `users` table in `fastapi_db`. Check `alembic/versions/` — a new migration file should appear there.

## 9. Run the application

```
uvicorn main:app --reload
```

You should see startup logs and:

```
Uvicorn running on http://127.0.0.1:8000
```

## 10. Verify

- Health check: http://127.0.0.1:8000/health → `{"status": "ok"}`
- Version: http://127.0.0.1:8000/version → `{"app_name": "...", "version": "..."}`
- Swagger docs: http://127.0.0.1:8000/docs
- OpenAPI schema: http://127.0.0.1:8000/openapi.json

Take screenshots of these four for the submission.

## 11. Test registration/login (optional, confirms JWT + DB write)

In `/docs`, expand `POST /auth/register`, click "Try it out", and submit:

```json
{
  "full_name": "Test User",
  "email": "test@example.com",
  "password": "password123"
}
```

Then call `POST /auth/login` with the same email/password — you should receive an `access_token`.

## 12. Commit and push

```
git init
git add .
git commit -m "Initial FastAPI backend setup: app, DB, alembic, auth, swagger"
git remote add origin <your_repo_url>
git push -u origin main
```

Add a `.gitignore` (see below) before committing so `.venv/` and `.env` aren't pushed.

## Project structure

```
fastapi_app/
├── alembic/
│   ├── versions/
│   ├── env.py
│   └── script.py.mako
├── core/
│   ├── config.py         # Settings loaded from .env
│   ├── database.py       # SQLAlchemy engine/session/Base
│   ├── security.py       # JWT + password hashing
│   └── logging_config.py
├── models/
│   └── user.py
├── routes/
│   ├── auth.py            # /auth/register, /auth/login
│   ├── users.py
│   ├── tenants.py
│   ├── marketplace.py
│   ├── subscriptions.py
│   ├── notifications.py
│   ├── admin.py
│   ├── ai_chatbot.py
│   ├── ai_resume.py
│   └── ai_document.py
├── templates/
├── .env
├── .env.example
├── alembic.ini
└── main.py
```

## Troubleshooting

- **`Access denied for user`**: DB_USER/DB_PASSWORD in `.env` don't match MySQL credentials.
- **`Unknown database 'fastapi_db'`**: run the `CREATE DATABASE` step again.
- **`ModuleNotFoundError`**: virtual environment isn't activated, or `pip install -r requirements.txt` wasn't run.
- **Alembic `Target database is not up to date`**: run `alembic upgrade head` before generating a new revision.
