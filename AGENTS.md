# Engineering instructions

IssueFlow is a ticket tracker web service: Python 3.11+, FastAPI, SQLite, pytest, ruff.

## Commands

- Activate the environment first: `.venv\Scripts\Activate.ps1` (Windows) or `source .venv/bin/activate`
- Tests: `pytest -q`
- Lint: `ruff check .`
- Single module: `pytest tests/test_tickets.py -q`

## Architecture

- `app/api` -> `app/services` -> `app/repositories` (see `docs/architecture.md`).
- Keep business logic out of HTTP handlers.
- Priorities are stored as integers. Convert with `PRIORITY_LABELS` and `PRIORITY_VALUES` in `app/domain.py`.

## Conventions

- Raise `ApiError` from `app/errors.py` for every error. Existing clients depend on the
  `{"error": {"code": ..., "message": ...}}` response format.
- Do not copy or extend `app/legacy/`. It serves the deprecated `/v0` endpoint for older clients.
  Never use `legacy_error`.
- Filtering, sorting and pagination happen in SQL, never in Python after the query.
- The default ticket listing hides closed tickets. Keep this behaviour unless asked to change it.
- Closed tickets can only be reopened (`409 ticket_closed`).
- New dependencies require approval.

## Verification

- Preserve existing API contracts.
- Add tests for behavioural changes.
- Do not delete or weaken existing tests.
- Report the commands you actually ran and their results.
