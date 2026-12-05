# Status and sources

This page is the audit trail for public claims. If a sentence in the README is specific, it should be traceable to a file under `evidence/` or to a public document linked here.

Derived on 5 December 2026 from hashed working copies used to build the Grok for Builders demo (application text v6, lab battery of 1 December 2026, call metadata of 10 November 2026, a rules-based notice of 19 November 2026, and the owner-app contract). The mid-call consult design is described without timing figures. Raw recordings, raw transcripts, and unsanitized metadata are **not** copied into this repository.

## Working today

| Claim | Status | Source in this repository |
| --- | --- | --- |
| Real inbound and outbound calls on a +34 number, Grok realtime voice over SIP | Evidenced by two recorded calls on 10 November 2026 (inbound greeting; outbound echo-test). The number itself is not published. | [evidence/real_calls_20261110.md](../evidence/real_calls_20261110.md) |
| AI disclosure in the first inbound sentence | Verbatim opening line of that inbound recording | same |
| Rules-based post-call notice, no model, no model cost | Notice of 19 November 2026 | [evidence/postcall_notice_20261119.md](../evidence/postcall_notice_20261119.md) |

## Tested in simulation

| Claim | Status | Source in this repository |
| --- | --- | --- |
| Recognition of a saved contact, implemented and tested in simulation | Lab scene in the demo, from a 1 December 2026 text run; contact lookup, not a retained conversational history; not shown on a real call, and not listed as already working | [evidence/lab_battery_20261201.md](../evidence/lab_battery_20261201.md), [evidence/application_text.md](../evidence/application_text.md) |
| Two-sided simulated call with the live voice engine, in natural order | Labeled lab scene in the demo (synthetic caller, production greeting and voice); not a real telephone call | [evidence/application_text.md](../evidence/application_text.md) |

## In progress, proposed, or simulated

| Claim | Status | Source |
| --- | --- | --- |
| Owner PWA with live cards and mid-call questions | App and contract exist; mid-call video scene is scripted; live adapter not connected to the call engine | [evidence/owner_app_card_ttl.md](../evidence/owner_app_card_ttl.md), [evidence/application_text.md](../evidence/application_text.md) |
| Inbound receiver fully on a cloud VM | Rehearsal still pending; not claimed as already running | [evidence/application_text.md](../evidence/application_text.md) |
| Parallel mid-call consult with a context guard | Design under evaluation; no timing or success-rate figures are claimed. Not applied on the live path, which still blocks. | [evidence/parallel_consult_20261205.md](../evidence/parallel_consult_20261205.md) |
| End-to-end HD audio (G.722) | xAI SIP documents G.722; the current trunk's official codec lists do not. Not claimed. | [docs/architecture.md](architecture.md) |
| Spoken post-call summary in the demo | Simulated (synthesized voice reading a scripted clinic summary) | [evidence/application_text.md](../evidence/application_text.md) |

## Public documents cited

- xAI, *SIP phone calls* (Speech to Speech): codecs G.711 μ-law, G.711 A-law, G.722; signed incoming-call webhook. <https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip>
- Trunk codec lists in official setup and interface material: G.711 A-law and μ-law, G.729, GSM, Speex (no G.722 or Opus in those lists).

## Figures

See the table in the README and the individual files under `evidence/`. Lab latency is explicitly not comparable to a real SIP call. The 1.015 s / 1.02 s figures are from a single outbound echo-test call.

## Checksums of the unsanitized origins

These hashes identify the working copies the extracts were taken from. The files themselves are not in this repository.

| Origin (kept outside this repository) | SHA-256 |
| --- | --- |
| Lab battery results, 1 December 2026 (`resultados.json`) | `f043951ae1d204fc70c8746ec5111ffa85dd7c7d240fdd6edee02eb33e04adb0` |
| Inbound call metadata, 10 November 2026 (`meta.json`) | `0d3084b324fe0ead002e3068062345ec806e924b70b9861f029d66410d457b05` |
| Outbound echo-test metadata, 10 November 2026 (`meta.json`) | `cbb22bce6b0b142bf8bcc7a18b022f5fe6007a9f40ecfd16132fbd1144751f68` |
| Rules-based notice, 19 November 2026 | `24ad26fa113932096f9bf0a5f03048dd3a630c751a568f236ddc375ad5ebf7ff` |
| Owner-app script used for the demo (`liveScripts.ts`) | `ecb09a3fcbed7e78e217c8f0cb062ee31804df12641d065a9b0d0f0358c8e76f` |

The 25-second card deadline is the constant `CARD_TTL_MS = 25_000` in the owner-app contract (verified in a contract test). That source file is not copied here; the constant is restated in [evidence/owner_app_card_ttl.md](../evidence/owner_app_card_ttl.md).
