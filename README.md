# Doki

Doki is an AI phone assistant built by Antonio López Garnés. It answers and places real phone calls on a Spanish (+34) number, speaking Spanish with [Grok realtime voice](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip) over SIP.

This repository is a **public presentation** of the project for the Grok for Builders application. It is not the production codebase. It contains documentation, a few sanitized illustrative examples, and sourced figures. It does not contain credentials, phone numbers, call recordings, or deployable services.

## The problem

A lot of important calls still happen on the phone: a clinic offering two appointment slots, a relative leaving a message, a missed enquiry while the owner is busy. Voicemail is one-way. A generic auto-attendant cannot remember a known contact, cannot ask the owner before it commits, and cannot report back in a useful way.

Doki is built to take those calls in the owner's name, stay within what it is allowed to do, and tell the owner what happened.

## What already works

- **Real inbound and outbound calls** on a +34 number, using Grok realtime voice over SIP.
- **An AI disclosure in the first sentence** of the inbound greeting. On a recorded inbound call of 10 November 2026, Doki opened with: *«Buenas tardes, soy Doki, la asistente personal de IA de Antonio López Garnés. ¿En qué puedo ayudarle?»*
- **A rules-based post-call notice** to the owner, written without a model and at no model cost.
- **Memory per contact**, implemented and tested in a lab simulation. It has not yet been shown on a recorded real call.

## In progress, or shown only as a simulation

- **The owner app** (an installable PWA) with live call cards and mid-call questions. The mid-call card in the demo video is scripted. The app and its backend exist; they are not yet driving the live call engine.
- **Moving inbound calls fully to a cloud VM.** A rehearsal of that cutover is still pending. This repository does not claim that inbound service already runs unattended in the cloud.
- **Mid-call reasoning in parallel**, so Doki can keep listening while a reasoning model looks something up, then **revalidate the context** before it speaks. This is designed and measured in a small text simulation. It is **not** applied on the live call path, where the supervisor consult is still blocking.
- **End-to-end HD audio (G.722).** xAI's SIP interface documents G.711 μ-law, G.711 A-law and G.722. The current trunk is documented for G.711 (and other narrowband codecs). This project does not claim HD calls today.

## Demo

A short product video accompanies the Grok for Builders application. Every scene is labeled on screen as a real recording or as a simulation.

**Video:** _[link to be added]_

What the video shows, in order:

1. **Real call, recorded voice** (10 November 2026) — inbound greeting, AI disclosure in the first sentence. The owner's full name is spoken, as in the recording. The phone number is masked.
2. **Real call, recorded voice** (10 November 2026) — outbound test call to an automated echo-test line, on the same +34 number.
3. **Simulated, synthesized voice** — Doki greets a fictional known contact by name and takes a callback request. Lab text from 1 December 2026, voices synthesized.
4. **Simulated, synthesized voice, in progress** — a clinic offers two slots; the owner picks one on a scripted app card; Doki confirms. This is not a live booking.
5. **Real + simulated** — a real rules-based text notice (19 November 2026, no model) next to a simulated spoken summary of the scripted clinic appointment.

Until the public URL is added, treat the line above as a placeholder.

## How it works

```mermaid
flowchart LR
  PSTN[Caller on the telephone network] --> Trunk[SIP trunk]
  Trunk --> XSIP[xAI Grok Voice over SIP]
  XSIP -->|signed incoming-call webhook| Doki[Doki call session]
  Doki -->|WebSocket| Voice[Grok realtime voice]
  Voice --> Doki
  Doki -.->|optional mid-call consult| Reason[xAI reasoning model]
  Reason -.-> Doki
  Doki --> Mem[(Contact memory)]
  Doki --> Notice[Rules-based owner notice]
  App[Owner PWA] -.->|in progress| Doki
  Notice -.-> App
```

1. A caller reaches the +34 number. The SIP trunk delivers the call to xAI's SIP interface for Grok Voice.
2. xAI sends a **signed** `realtime.call.incoming` webhook. Doki attaches a Grok realtime voice session to that call over a WebSocket and speaks with the caller.
3. For questions that need more than a spoken reply, Doki can consult an xAI reasoning model. **Today that consult blocks the turn.** A proposed design (see below) would run it in the background, keep listening, and only speak the result after a context guard has checked that the caller has not moved on.
4. After the call, a small rules-based watcher writes a text notice for the owner — duration, turn counts, a reference — without calling a model.
5. The owner PWA is meant to show the live call, mid-call questions, history, contacts and memory. That path is still being connected.

A slightly longer description, including codecs and the owner app, is in [docs/architecture.md](docs/architecture.md).

## Technical decisions

**Realtime voice over SIP, with G.711 as the working codec.** Doki uses xAI's Direct SIP interface rather than a custom media server. Official xAI documentation lists G.711 μ-law, G.711 A-law and G.722, and does not list Opus. The current trunk documents G.711 A-law and μ-law (and G.729, GSM and Speex). Calls today are therefore described as ordinary telephony audio, not as end-to-end HD.

**A reasoning supervisor, with a context guard before the answer is spoken.** The essential product requirement is that Doki can think and look something up *while it is still listening*. If the caller changes the subject or already resolves the question, a late answer must not be read out. A 5 December 2026 study measured a proposed design, on a text bench, not on a live SIP call:

- Immediate short bridge phrase, consult in a background task, then a **guard**: take the original question, the result, and the latest caller turn; speak one sentence only if the result is still relevant; otherwise stay silent about it.
- A bare `role=system` item did not trigger a realtime response in that bench, so the guard is injected as a tagged user item. That is an API behavior to be treated carefully, not a trick to hide from the caller.
- With a synthetic five-second consult (N = 3): the next spoken turn was about 0.6–1.1 s with the parallel design, versus about 6 s when the live path blocked; time to the conclusion was about 7 s versus about 10 s. With the guard, a stale result was not spoken on a topic change (3/3) or after the caller had already resolved it (3/3). Without the guard, those checks failed or were unreliable.
- This design is **not in production**. An illustrative sketch is in [`examples/context_guard.py`](examples/context_guard.py).

**The owner stays in the loop for commitments.** When a caller asks Doki to book or confirm something, the intended path is a mid-call card with a short deadline (25 seconds in the app contract) and a safe fallback if the owner does not answer in time — never confirm, never invent. The card in the demo video is scripted; the live engine is not yet wired to the app.

## Stack

| Layer | What Doki uses |
| --- | --- |
| Telephony | SIP trunk into [xAI Direct SIP](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip) |
| Voice | Grok realtime voice (`grok-voice-latest`) |
| Mid-call reasoning | An xAI reasoning model, used as a supervisor |
| Call session and notices | Python, asyncio |
| Owner app | TypeScript, an installable PWA (mock data today; live transport designed, not yet driving calls) |
| Memory | Per-contact records, tested in lab |

## Security and privacy

- Doki identifies itself as an AI in the first inbound sentence.
- Incoming SIP calls are expected to arrive through xAI's **signed webhook** (timestamped signature headers and a signing secret that must never be logged or committed).
- This public repository contains **no** phone numbers, recordings, tokens, or personal data of callers. Phone numbers in the demo video are masked.
- After a call, the owner can receive a short rules-based notice. Fuller transcripts and audio, when they are kept, stay in protected local storage and are not published here.
- Logs and examples in this repository are written so that secrets, numbers and internal host names do not appear.

Details: [docs/security-and-privacy.md](docs/security-and-privacy.md).

## Figures, with sources

Every number below is copied from a sanitized extract in [`evidence/`](evidence/). None of them is a production SLA.

| Figure | What it is | What it is not | Source in this repo |
| --- | --- | --- | --- |
| 72 / 72 | Lab dialogue runs on 1 December 2026 | Not live SIP calls | [evidence/lab_battery_20261201.md](evidence/lab_battery_20261201.md) |
| 0 leaks flagged | The lab leak detector was quiet on all 72 runs | Not a claim about every real call ever made | same |
| 80.7% completed task, 0% with a leak, 45% robotic phrasing | Quality subset of that battery (n = 60, of which 57 attributable) | Not a marketing conversion rate | same |
| Inter-turn p50 0.81 s, p95 1.10 s | Lab text timings, 249 turns | The lab notes say this path does not go through the SIP trunk or TTS, and must not be compared with a real call | same |
| 26.1 s and 27.0 s | Durations of the two recorded real calls on 10 November 2026 | Not an average | [evidence/real_calls_20261110.md](evidence/real_calls_20261110.md) |
| 1.015 s WebSocket / 1.02 s RTP | Median latency fields stored on the outbound echo-test call | A single call (n = 1), to an automated echo line | same |
| 21 s, two turns each side | Real rules-based notice of 19 November 2026 | The spoken summary next to it in the video is simulated | [evidence/postcall_notice_20261119.md](evidence/postcall_notice_20261119.md) |
| 25 s | Mid-call card deadline in the owner-app contract | The video card is scripted | [evidence/owner_app_card_ttl.md](evidence/owner_app_card_ttl.md) |
| 0.6–1.1 s vs ~6 s; ~7 s vs ~10 s; guard 3/3 | Parallel-consult text bench, 5 December 2026, N = 3 | Not applied on the live path | [evidence/parallel_consult_20261205.md](evidence/parallel_consult_20261205.md) |

A fuller status table is in [docs/status-and-sources.md](docs/status-and-sources.md).

## Why Grok for Builders

Doki is already a real-world use of the Grok API and of Grok Voice over SIP, in Spanish, on a production telephone number. Higher limits and earlier access to voice and agent features would help finish two concrete things: the owner app with live call cards and mid-call questions, and the move of inbound calls onto a cloud VM. In return, the project can give detailed feedback on Grok Voice over SIP and on running Grok in production telephony.

## This repository

```
README.md                 This page
LICENSE                   All rights reserved (see the note below)
docs/                     Short architecture, security, and status pages
examples/                 Small, sanitized sketches — not production code
evidence/                 Sanitized extracts behind every figure
security/secret-scan.md   Last local secret scan of this tree
```

There is no license to the production system, because that system is not published here. The default for this presentation repository is **all rights reserved**. A permissive license such as MIT would make sense only if the owner later wants other people to reuse these pages and examples as-is.

## Application text

The Grok for Builders application text, aligned with the demo video, is kept in [evidence/application_text.md](evidence/application_text.md).
