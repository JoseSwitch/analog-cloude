# Release 0.1.0 — Demo Task Manager

Release date: 2026-07-24

Highlights

- Adds a small Task Manager demo with a Flask backend, SQLite persistence, and simple frontend with AJAX.
- Authentication via `Flask-Login` and API routes protected with `@login_required`.
- Docker support (`Dockerfile`, `docker-compose.yml`) for running the demo locally.
- CI workflow (`.github/workflows/ci.yml`) runs `pytest` on push/PR.

Quick start

```powershell
# Create branch and push (run locally where git is installed)
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\scripts\create_pr.ps1 -CreatePR

# Or run docker locally
docker compose up --build
```

Notes

- Tests pass locally: `pytest` → 2 passed (some SQLAlchemy warnings).
- After pushing the branch and opening a PR, CI will run automatically.
