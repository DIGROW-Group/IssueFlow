"""Ticket values shared by the service layer and the HTTP layer."""

STATUSES = ("open", "in_progress", "closed")

# Priorities are stored as integers in the database and exposed as labels.
PRIORITY_LABELS = {1: "low", 2: "medium", 3: "high"}
PRIORITY_VALUES = {label: value for value, label in PRIORITY_LABELS.items()}
