# Doki

Doki is an AI phone assistant built by Antonio López Garnés. It answers and places real phone calls on a Spanish (+34) number, speaking Spanish with [Grok realtime voice](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip) over SIP.

Doki runs on the xAI API end to end — Grok realtime voice and Grok reasoning models — and is being developed by a team of Grok Bot agents (engineering, QA, operations, review), all within one X unified subscription. The Spanish (+34) number is provided by a telephony carrier; that carrier is not part of xAI.

This repository is a **public presentation** of the project for the Grok for Builders application. It is not the production codebase. It contains documentation, a few sanitized illustrative examples, and sourced figures. It does not contain credentials, phone numbers, call recordings, or deployable services.

## The problem

A lot of important calls still happen on the phone: a clinic offering two appointment slots, a relative leaving a message, a missed enquiry while the owner is busy. Voicemail is one-way. A generic auto-attendant cannot remember a known contact, cannot ask the owner before it commits, and cannot report back in a useful way.

Doki is built to take those calls in the owner's name, stay within what it is allowed to do, and tell the owner what happened.

## What already works

- **Real inbound and outbound calls** on a +34 number, using Grok realtime voice over SIP.
- **An AI disclosure in the first sentence** of the inbound greeting. On a recorded inbound call of 10 November 2026, Doki opened with: *«Buenas tardes, soy Doki, la asistente personal de IA de Antonio López Garnés. ¿En qué puedo ayudarle?»*
- **A rules-based post-call notice** to the owner, written without a model and at no model cost.

## Tested in simulation

- **Recognition of a saved contact**, implemented and tested in a lab simulation. This is contact lookup, not a retained conversational history, and it has not yet been shown on a recorded real call.
- **A two-sided simulated call with the live voice engine**, in natural order: Doki greets first (the same opening used in production), a fictional synthetic caller leaves a message, and Doki replies. This is labeled as a simulation and is not a real telephone call.

## In progress, or shown only as a simulation

- **The owner app** (an installable PWA) with live call cards and mid-call questions. The mid-call card in the demo video is scripted. The app and its backend exist; they are not yet driving the live call engine.
- **Moving inbound calls fully to a cloud VM.** A rehearsal of that cutover is still pending. This repository does not claim that inbound service already runs unattended in the cloud.
- **Mid-call reasoning in parallel**, so Doki can keep listening while a reasoning model looks something up, then **revalidate the context** before it speaks. This design is under evaluation and is **not** applied on the live call path, where the supervisor consult is still blocking. No timing or success-rate figures are claimed yet.
- **End-to-end HD audio (G.722).** xAI's SIP interface documents G.711 μ-law, G.711 A-law and G.722. The current trunk is documented for G.711 (and other narrowband codecs). This project does not claim HD calls today.

## Demo

A short product video accompanies the Grok for Builders application. Every scene is labeled on screen as a real recording or as a simulation.

**Video:** [Doki in action (57 s)](https://github.com/marcilladiazyolanda-dotcom/doki-phone-assistant/blob/main/media/doki_in_action.mp4)

What the video shows, in order:

1. **Real call, recorded voice** (10 November 2026) — inbound greeting, AI disclosure in the first sentence. The owner's full name is spoken, as in the recording. The phone number is masked.
2. **Simulated call · live Doki voice engine · synthetic caller** — a two-sided lab simulation in natural order: Doki picks up and greets with the same opening used in production, a fictional caller leaves a message, and Doki replies. This is not a real telephone call. (A real outbound test call on the same +34 number still exists as evidence; it is not the scene shown here.)
3. **Simulated, synthesized voice** — Doki greets a fictional saved contact by name and takes a callback request. Lab text from 1 December 2026, voices synthesized. This shows contact lookup, not a retained conversational history, and it has not yet been shown on a real call.
4. **Simulated, synthesized voice, in progress** — a clinic offers two slots; the owner picks one on a scripted app card; Doki confirms. This is not a live booking.
5. **After the call, one screen at a time** — a real rules-based text notice (19 November 2026, no model), then a simulated spoken summary of the scripted clinic appointment.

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
  Doki --> Mem[(Saved contact lookup)]
  Doki --> Notice[Rules-based owner notice]
  App[Owner PWA] -.->|in progress| Doki
  Notice -.-> App
```

1. A caller reaches the +34 number. The SIP trunk delivers the call to xAI's SIP interface for Grok Voice.
2. xAI sends a **signed** `realtime.call.incoming` webhook. Doki attaches a Grok realtime voice session to that call over a WebSocket and speaks with the caller.
3. For questions that need more than a spoken reply, Doki can consult an xAI reasoning model. **Today that consult blocks the turn.** A proposed design (see below) would run it in the background, keep listening, wait until the line is quiet, and only then speak the result if a context guard finds that the question is still relevant.
4. After the call, a small rules-based watcher writes a text notice for the owner — duration, turn counts, a reference — without calling a model.
5. The owner PWA is meant to show the live call, mid-call questions, history, contacts and saved-contact lookup. That path is still being connected.

A slightly longer description, including codecs and the owner app, is in [docs/architecture.md](docs/architecture.md).

## Technical decisions

**Realtime voice over SIP, with G.711 as the working codec.** Doki uses xAI's Direct SIP interface rather than a custom media server. Official xAI documentation lists G.711 μ-law, G.711 A-law and G.722, and does not list Opus. The current trunk documents G.711 A-law and μ-law (and G.729, GSM and Speex). Calls today are therefore described as ordinary telephony audio, not as end-to-end HD.

**A reasoning supervisor, with a context guard before the answer is spoken.** The essential product requirement is that Doki can think and look something up *while it is still listening*. If the caller changes the subject or already resolves the question, a late answer must not be read out. A proposed design, still under evaluation and not applied on the live path, is:

- Speak a short bridge phrase immediately, and run the consult in the background while the session keeps listening.
- When the result arrives, wait until nobody is talking, then apply a **context guard**: speak one sentence only if the original question is still relevant; otherwise stay silent about the stale result. If the call has ended, the consult is cancelled and nothing is spoken.
- The guard runs as response instructions, never as a caller turn.
- Only one consult is in flight at a time; a newer one cancels the previous.

No timing or success-rate figures are claimed for this design yet. An illustrative sketch is in [`examples/context_guard.py`](examples/context_guard.py).

**The owner stays in the loop for commitments.** When a caller asks Doki to book or confirm something, the intended path is a mid-call card with a short deadline (25 seconds in the app contract) and a safe fallback if the owner does not answer in time — never confirm, never invent. The card in the demo video is scripted; the live engine is not yet wired to the app.

## Stack

| Layer | What Doki uses |
| --- | --- |
| Telephony | SIP trunk into [xAI Direct SIP](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip) |
| Voice | Grok realtime voice (`grok-voice-latest`) |
| Mid-call reasoning | An xAI reasoning model, used as a supervisor |
| Call session and notices | Python, asyncio |
| Owner app | TypeScript, an installable PWA (mock data today; live transport designed, not yet driving calls) |
| Saved contact | Recognition of a saved contact, tested in lab (not a retained conversational history) |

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
