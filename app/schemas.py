from typing import Literal

from pydantic import BaseModel, Field

PriorityLabel = Literal["low", "medium", "high"]
StatusLabel = Literal["open", "in_progress", "closed"]


class TicketCreate(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    description: str = ""
    priority: PriorityLabel = "medium"
    assignee: str | None = None


class TicketUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=200)
    description: str | None = None
    status: StatusLabel | None = None
    priority: PriorityLabel | None = None
    assignee: str | None = None


class Ticket(BaseModel):
    id: int
    title: str
    description: str
    status: StatusLabel
    priority: PriorityLabel
    assignee: str | None
    created_at: str


class TicketPage(BaseModel):
    items: list[Ticket]
    page: int
    page_size: int
    total: int
