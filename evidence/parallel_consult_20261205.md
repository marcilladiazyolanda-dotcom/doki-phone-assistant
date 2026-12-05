# Parallel consult with a context guard (study, 5 December 2026)

Sanitized summary of a voice-and-consult study dated 5 December 2026. Production source paths, patches, and quota notes from that study are omitted. Nothing described here has been applied to the live call path.

## Live path, as diagnosed in that study

The mid-call consult of the reasoning supervisor is **blocking**. If the caller speaks again while the consult is in flight, a late result is discarded and is not revalidated. Time to first audio (about 0.3–0.5 s) was not the problem being solved.

## Proposed design

1. Speak a short bridge phrase immediately.
2. Run the consult in a background task; keep the voice session listening.
3. When the result arrives, wait until nobody is talking, then inject a **guard**: the original question, the result, and an instruction to review the caller's latest turn — speak one sentence if it is still relevant; do not mention it if the topic changed or the caller already resolved it.
4. Only one consult in flight; a newer one cancels the previous.

A bare `role=system` item, on its own, did not trigger a realtime model response in that bench. The study therefore injects the guard as a tagged user item. That is an API behavior, and the wording has to be chosen so the model does not read the guard out loud.

## Text-bench figures (synthetic five-second consult, N = 3)

Approximate comparisons recorded by the study:

- Next spoken turn: about 6 s on the blocking live-style path; 0.6–1.1 s with the parallel design and guard.
- Time to the conclusion: about 10 s on the blocking path; about 7 s with the parallel design and guard.
- Stale result not spoken after a topic change: 3/3 with the guard; 0/3 without it.
- Stale result not spoken after the caller had already resolved the question: 3/3 with the guard; 1/3 without it.

Limits recorded by the study itself:

- N = 3, text bench, synthetic consult — not a live SIP call.
- One “topic change” success cell was 0/3 under a stricter script that also required mentioning a new detail which the bench had not injected. The guard's actual job (do not leak the stale result) still held 3/3. That is a limitation of the bench, not evidence that the guard failed.
- Barge-in was not concluded (the cut is done by the client, and the bench did not include that logic).
- An explicit VAD configuration was slower than the default; the study recommended leaving the default VAD alone.

An illustrative sketch of the guard, written for this repository and not taken from production, is in [`../examples/context_guard.py`](../examples/context_guard.py).
