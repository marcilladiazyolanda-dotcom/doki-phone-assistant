# Security and privacy

Doki handles live telephone conversations. This page states the practices that can be described in public. It is not a complete threat model, and it does not document internal deployment.

## AI disclosure

On inbound calls, Doki identifies itself as an AI in the first sentence. That is both a product rule and a transparency requirement. A recorded inbound call of 10 November 2026 opens with that disclosure and the owner's name. See [../evidence/real_calls_20261110.md](../evidence/real_calls_20261110.md).

## Signed webhooks

xAI's Direct SIP interface delivers inbound calls through a webhook (`realtime.call.incoming`) that is signed with a secret issued at registration. The documented headers are `webhook-id`, `webhook-timestamp` and `webhook-signature`. A receiver should reject unsigned, mistimed or invalid requests and must never log or commit the signing secret.

[`../examples/signed_webhook.py`](../examples/signed_webhook.py) is a short, generic sketch of that check. It is not the production receiver and it contains no secrets.

## Data that does not belong in public places

This repository is written so that it does **not** include:

- phone numbers (E.164 or otherwise)
- call recordings or raw transcripts of real callers
- API keys, webhook secrets, tokens or cookies
- internal host names, IP addresses or deployment paths
- identity documents or other sensitive personal data

The demo video masks the telephone number. The owner's name appears because it is part of the real inbound greeting and of this presentation.

When a fuller transcript or recording is kept for the owner, it stays in protected local storage. It is not published here, and it is not sent through the rules-based notice path as a full transcript.

## Owner control

Doki is meant to act in the owner's name, not as a free agent. Commitments (accepting an appointment, confirming a time) are intended to go through a mid-call question to the owner, with a short deadline and a fallback that does not confirm or invent. That owner-app path is still in progress.

If contact records are kept, they should only include what is useful and allowed: a name, a recent request, notes the owner has accepted. What has been shown so far is recognition of a saved contact in a lab simulation, not a retained conversational history and not a real call. This presentation does not publish any real contact records.

## This repository

Examples use fictional placeholders. A local secret scan is recorded in [`../security/secret-scan.md`](../security/secret-scan.md). If a future change introduces a number, a token or a path that should not be public, it should be removed before the repository is pushed.
