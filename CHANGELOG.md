# Changelog

All notable changes to this project will be documented in this file.

## [Unreleased]

### Added
- Continuous Integration: GitHub Actions workflow (`.github/workflows/ci.yml`) running `pytest`.
- Docker support: `Dockerfile` and `docker-compose.yml` for local demo.
- `pr_body.md` to help create a descriptive PR for this feature branch.
- Frontend UX polish: inline auth, AJAX task operations, and notifications in `app/templates/index.html`.
- Responsive styling improvements in `app/static/style.css`.
- Tests for authentication and unauthorized API access in `tests/test_app.py`.

### Changed
- README updates with setup, run and testing instructions.
- `app/__init__.py` and `app/routes.py` updated for `@login_required` and JSON unauthorized responses.

### Notes
- Tests pass locally: `pytest` → 2 passed (warnings from Flask-SQLAlchemy internals).
- To test the Docker demo locally, run: `docker compose up --build` (requires Docker).
