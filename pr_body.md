chore: add CI, Docker, README updates and frontend polish

Summary

Adds CI, Docker support, README improvements, frontend UX polish and tests.

Files added/changed

- Added: `Dockerfile`, `docker-compose.yml`, `.dockerignore`
- Added: `.github/workflows/ci.yml`
- Updated: `README.md`
- Updated: `app/templates/index.html` (AJAX auth, inline notifications, DOM updates)
- Updated: `app/static/style.css` (modern responsive styles)
- Updated: `app/__init__.py`, `app/routes.py` (login-required cleanup, JSON unauthorized handler)
- Added/Updated tests: `tests/test_app.py` (auth/unauthorized tests)

Notes

- Tests pass locally: `pytest` → 2 passed (warnings from Flask-SQLAlchemy internals).
- Docker & CI configs included; run `docker compose up --build` locally (Docker required).

Suggested next steps

1. Push branch and open PR:

```powershell
git checkout -b feat/demo
git add -A
git commit -m "chore: add CI, Docker, README updates and frontend polish"
git push -u origin feat/demo
```

2. Open PR on GitHub (you can paste this file as the PR body). 3. After CI passes, consider merging and running the demo via Docker.
