# Examples

Short, self-contained sketches. They are here to explain two design choices, not to run a telephone system.

- [`context_guard.py`](context_guard.py) — keep listening during a mid-call consult, then revalidate the context before speaking.
- [`signed_webhook.py`](signed_webhook.py) — reject an unsigned or stale incoming-call webhook.

Neither file is production code. Neither file contains credentials, phone numbers, or host names. Pointing these sketches at a live account will not set up Doki.
