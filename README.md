# IssueFlow

A small ticket tracker used as the practice project for the training sessions on coding agents.
Python, FastAPI, SQLite, pytest and ruff.

## Setup

You need Python 3.11 or later and Git.

```powershell
git clone <repository address> issueflow
cd issueflow
python -m venv .venv
.venv\Scripts\Activate.ps1          # macOS or Linux: source .venv/bin/activate
pip install -r requirements.txt
```

Check that everything works:

```powershell
pytest -q
ruff check .
```

Both commands must succeed before the session.

## Run the service

```powershell
uvicorn app.main:app --reload
```

Then open http://127.0.0.1:8000/docs to try the endpoints.
The database file `issueflow.db` is created and filled with sample tickets on first start.
Delete it to start again from the sample data.

## Checkpoints

The session uses Git tags so that everyone can return to the same starting point:

```powershell
git tag --list "checkpoint-*"
git switch -c my-work checkpoint-01-start
```

See `docs/architecture.md` for how the code is organised.
