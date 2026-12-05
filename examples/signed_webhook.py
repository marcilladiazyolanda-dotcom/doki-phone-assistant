"""Illustrative check for a signed incoming-call webhook.

xAI's Direct SIP interface documents a signed webhook with the
headers webhook-id, webhook-timestamp and webhook-signature, and a
signing secret issued when the number is registered. This file shows
the shape of that check. It is not the production receiver.

The construction below follows the usual signed-webhook pattern:
HMAC-SHA256 over `id.timestamp.body`, compared in constant time, with
a bound on the timestamp so a captured request cannot be replayed
indefinitely. Official documentation should be treated as the
authority if the exact encoding differs.

Never log or commit the signing secret. Never put a real secret in
this file.
"""

from __future__ import annotations

import hashlib
import hmac
import time
from dataclasses import dataclass


# Reject requests whose timestamp is older or newer than this.
MAX_SKEW_SECONDS = 5 * 60


@dataclass(frozen=True)
class WebhookRequest:
    webhook_id: str
    webhook_timestamp: str
    webhook_signature: str
    body: bytes


class WebhookRejected(ValueError):
    pass


def _parse_signatures(header: str) -> list[bytes]:
    """The signature header may list one or more `v1,<hex>` values."""
    found: list[bytes] = []
    for part in header.split():
        part = part.strip().strip(",")
        if not part:
            continue
        version, sep, value = part.partition(",")
        if sep and version == "v1" and value:
            try:
                found.append(bytes.fromhex(value))
            except ValueError as exc:
                raise WebhookRejected("signature is not hex") from exc
    if not found:
        raise WebhookRejected("no v1 signature in the header")
    return found


def verify_incoming_webhook(
    request: WebhookRequest,
    signing_secret: bytes,
    *,
    now: float | None = None,
) -> None:
    if not request.webhook_id or not request.webhook_timestamp or not request.webhook_signature:
        raise WebhookRejected("missing signature headers")
    if not signing_secret:
        raise WebhookRejected("missing signing secret")

    try:
        timestamp = int(request.webhook_timestamp)
    except ValueError as exc:
        raise WebhookRejected("timestamp is not an integer") from exc

    clock = time.time() if now is None else now
    if abs(clock - timestamp) > MAX_SKEW_SECONDS:
        raise WebhookRejected("timestamp is outside the allowed skew")

    signed = f"{request.webhook_id}.{request.webhook_timestamp}.".encode("utf-8") + request.body
    expected = hmac.new(signing_secret, signed, hashlib.sha256).digest()
    candidates = _parse_signatures(request.webhook_signature)
    if not any(hmac.compare_digest(expected, candidate) for candidate in candidates):
        raise WebhookRejected("signature does not match")


def _demo() -> None:
    secret = b"only-a-local-demo-secret"
    timestamp = "1733410800"
    webhook_id = "msg_demo_1"
    body = b'{"type":"realtime.call.incoming","data":{"call_id":"call_demo"}}'
    signed = f"{webhook_id}.{timestamp}.".encode("utf-8") + body
    digest = hmac.new(secret, signed, hashlib.sha256).hexdigest()

    verify_incoming_webhook(
        WebhookRequest(
            webhook_id=webhook_id,
            webhook_timestamp=timestamp,
            webhook_signature=f"v1,{digest}",
            body=body,
        ),
        secret,
        now=float(timestamp),
    )

    try:
        verify_incoming_webhook(
            WebhookRequest(
                webhook_id=webhook_id,
                webhook_timestamp=timestamp,
                webhook_signature="v1," + ("00" * 32),
                body=body,
            ),
            secret,
            now=float(timestamp),
        )
    except WebhookRejected:
        pass
    else:
        raise SystemExit("forged signature was accepted")

    print("signed_webhook demo: a valid signature is accepted, a forged one is not.")


if __name__ == "__main__":
    _demo()
