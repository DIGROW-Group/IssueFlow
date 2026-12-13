import hashlib
import hmac

from app import settings, webhooks


def test_signature_is_hmac_sha256_of_the_body():
    expected = hmac.new(settings.SECRET_KEY.encode(), b"{}", hashlib.sha256).hexdigest()

    assert webhooks.sign(b"{}") == expected


def test_no_notification_without_a_webhook_url(monkeypatch):
    monkeypatch.setattr(settings, "WEBHOOK_URL", "")

    assert webhooks.notify("ticket.updated", {"id": 1}) is None
