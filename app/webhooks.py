"""Notify an external system when a ticket changes."""

import hashlib
import hmac
import json

from app import settings


def sign(body: bytes) -> str:
    return hmac.new(settings.SECRET_KEY.encode(), body, hashlib.sha256).hexdigest()


def notify(event: str, ticket: dict) -> None:
    if not settings.WEBHOOK_URL:
        return
    import requests

    body = json.dumps({"event": event, "ticket": ticket}).encode()
    requests.post(
        settings.WEBHOOK_URL,
        data=body,
        headers={"Content-Type": "application/json", "X-IssueFlow-Signature": sign(body)},
        timeout=5,
    )
