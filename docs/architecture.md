# Architecture

IssueFlow is a small ticket tracker exposed as a JSON web service.

## Layers

```
HTTP request
  -> app/api/            routes: read parameters, call one service function, return the result
  -> app/services/       business logic and validation
  -> app/repositories/   SQL queries against SQLite
```

- `app/schemas.py` holds the request and response models.
- `app/domain.py` holds the allowed statuses and priorities.
- `app/errors.py` holds the error type and the error response format.
- `app/database.py` opens connections and creates the schema. `app/seed.py` holds the sample tickets.

## Endpoints

| Method | Path | Purpose |
|---|---|---|
| GET | `/tickets` | List tickets, paginated (`page`, `page_size`), optional `status` and `assignee` filters, optional `q` title search, `sort` and `order` |
| GET | `/tickets/{id}` | One ticket |
| POST | `/tickets` | Create a ticket |
| PATCH | `/tickets/{id}` | Update a ticket |
| GET | `/tickets/{id}/attachment?file=` | Download an attachment from `uploads/` |
| DELETE | `/admin/closed-tickets` | Delete every closed ticket (header `X-Admin-Token`) |

## Database

One table, `tickets`: `id`, `title`, `description`, `status`, `priority`, `assignee`, `created_at`.
