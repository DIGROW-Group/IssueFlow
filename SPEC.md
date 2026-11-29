# Ticket search

## Goal

Allow users to search existing tickets by title.

## Interface

`GET /tickets?q=<text>`

## Acceptance criteria

- Search is case-insensitive.
- Partial title matches are supported.
- Search is optional: a missing or empty `q` returns the normal listing.
- Search combines with the `status` filter and keeps the default rule (closed tickets hidden).
- Existing pagination is preserved, and `total` counts the matching tickets only.
- No matching tickets returns an empty list with `total` equal to 0.
- `%` and `_` in the search text are treated as ordinary characters.

## Out of scope

- Full-text search infrastructure.
- Searching descriptions, comments or attachments.
- Database schema changes.
