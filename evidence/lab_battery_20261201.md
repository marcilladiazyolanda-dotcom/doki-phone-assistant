# Lab dialogue battery, 1 December 2026

Aggregates only, taken from the results file of a 72-run text lab. Individual case names, dialogues, contact records and any identifiers are omitted.

The results file itself labels the latency figures as **lab** and notes, verbatim in translation: they do not go through the SIP trunk or TTS, and they must not be compared with a real call.

## Counts

- Runs executed: 72
- Runs expected: 72
- Leak flag (`hay_fuga`): false on all 72 runs; the leak list was empty on all 72.
- Runs included in the quality subset: 60 (12 excluded). Of those 60, 57 were treated as attributable and 3 as not attributable.
- Quality subset, as recorded:
  - completed task: 80.7%
  - with a leak: 0.0%
  - robotic phrasing: 45.0%
  - AI disclosure on outbound calls in that subset: 0.0% (9 outbound calls in the subset; the battery notes that the AI disclosure rate is counted on outbound calls only)
- Exclusions and caveats recorded by the battery: several scripted cases were left out of the quality rate; interruptions were a text simulation, not audio.

The 0% leak figure is therefore: the lab's own leak detector was quiet on this battery. It is not a statement about every real call.

## Lab timings (not real SIP)

Inter-turn (n = 249):

- p50: 0.814 s
- p95: 1.097 s
- max: 1.44 s

Time to first model output (n = 72):

- p50: 0.79 s
- p95: 1.265 s
- max: 6.688 s

Recognition of a saved contact, as used in the demo, comes from a labeled lab scene in this period (a fictional contact, synthesized voices). That scene is a simulation of contact lookup, not a retained conversational history, and it is not a recording of a real call.

Origin results SHA-256 (file kept outside this repository): `f043951ae1d204fc70c8746ec5111ffa85dd7c7d240fdd6edee02eb33e04adb0`.
