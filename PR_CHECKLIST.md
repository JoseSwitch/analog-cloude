# PR Checklist

This branch is ready for review. Follow these final local steps to open the pull request.

## Ready items

- ✅ Backend API with Flask + SQLAlchemy
- ✅ Authentication with Flask-Login
- ✅ Frontend UI with AJAX task management
- ✅ Inline login/register UI
- ✅ Frontend notification feedback
- ✅ Tests added: `tests/test_app.py`, `tests/test_frontend.py`
- ✅ Docker support: `Dockerfile`, `docker-compose.yml`, `.dockerignore`
- ✅ CI workflow: `.github/workflows/ci.yml`
- ✅ Docs and release notes: `README.md`, `CHANGELOG.md`, `RELEASE.md`
- ✅ PR helper script: `scripts/create_pr.ps1`
- ✅ PR body draft: `pr_body.md`

## Local next steps

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
.\scripts\create_pr.ps1 -CreatePR
```

If your environment does not have `gh`, skip `-CreatePR` and create the PR manually using the branch name printed by the script.

## Optional verification

```powershell
python -m pytest -q
docker compose up --build
```

## Notes

- `git` is required locally to commit/push.
- `docker` is required locally to run the container demo.
