# Secret scan

Scan of this presentation repository, run locally on 2026-12-05 18:21 CET. Nothing was pushed.

## Tools

- [gitleaks](https://github.com/gitleaks/gitleaks) **v8.30.1** (linux_x64 release), directory scan of the tree.
- A second, local regex and literal pass for things a generic secret scanner may not treat as secrets, but that this presentation must not contain.

## gitleaks

Command:

```
gitleaks dir . --no-banner
```

Result: **no leaks found**. About 49.5 KB scanned.

## Additional pass

Patterns and literals checked across every file in the tree (except `.git`):

- E.164-like values (`+` followed by 8–15 digits; Spanish mobile/landline shapes)
- IPv4 addresses
- PEM / OpenSSH private key blocks
- `Bearer` tokens, `sk-live` / `sk-proj` style keys, `api_key=` / `secret=` assignments
- `XAI_API_KEY`, `OPENAI_API_KEY`
- the word `ntfy`
- internal product paths (`doki_live`, `RECUPERACION`, `/home/box/.doki`)
- overlay-network host names and product names that must stay out of a public presentation
- Spanish DNI-like tokens (8 digits and a letter)
- personal email patterns
- `role=system` and “tagged user item” (a mechanism that must not appear in this presentation)

A known production telephone number, read only from a private working copy and never written here, was also searched for. It is **absent**.

Result: the only matches for the literals `ntfy` and the internal path names are the lines in this file that list what was searched. No other file matched. **no secrets found.**

## Notes

- [`examples/signed_webhook.py`](../examples/signed_webhook.py) uses the placeholder secret `only-a-local-demo-secret` and a made-up webhook id. gitleaks did not flag it. It is not a real credential.
- [`examples/context_guard.py`](../examples/context_guard.py) uses fictional appointment wording only.
- Official public documentation URLs (xAI SIP) are included on purpose.
