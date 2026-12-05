# Parallel consult with a context guard

Design under evaluation. No timing or success-rate figures are claimed yet.

This page describes a proposed mid-call consult, not something applied on the live call path. On the live path today the reasoning supervisor is **blocking**: the voice turn waits for the result.

## Proposed design

1. Speak a short bridge phrase immediately (in the formal *usted* register used on calls, for example «Un momento, lo miro.»).
2. Run the consult in a background task, and keep the voice session listening.
3. When the result arrives, **wait until nobody is talking**, then apply a **context guard** against the caller's latest turn: speak one sentence only if the original question is still relevant; if the caller changed the subject or already resolved it, do not mention the stale result.
4. The guard runs as response instructions, never as a caller turn.
5. Only one consult is in flight at a time; a newer one cancels the previous. If the call ends, the consult is cancelled and the result is not spoken.

An illustrative sketch of this order of operations, written for this repository and not taken from production, is in [`../examples/context_guard.py`](../examples/context_guard.py).
