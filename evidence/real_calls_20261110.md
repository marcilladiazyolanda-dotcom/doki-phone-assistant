# Real calls of 10 November 2026

Sanitized notes from the call metadata used in the demo video. Phone numbers, raw metadata files, and full transcripts are not included. Times below follow the recordings' own metadata (Europe/Madrid).

## Inbound

- Date: 10 November 2026, mid-afternoon (the demo labels the greeting at 15:20 Europe/Madrid).
- Direction: inbound, real call, recorded voice.
- Duration in metadata: 26.1 seconds.
- How it ended, as recorded: the WebSocket session closed.
- Errors listed in metadata: none.
- Opening line, verbatim, first turn (Doki, at 3.2 s):

  > Buenas tardes, soy Doki, la asistente personal de IA de Antonio López Garnés. ¿En qué puedo ayudarle?

  That sentence is the public evidence for the AI disclosure. The rest of the transcript is omitted so that a caller's words are not published here.
- The telephone number is not published. In the demo video it is masked.

Origin metadata SHA-256 (file kept outside this repository): `0d3084b324fe0ead002e3068062345ec806e924b70b9861f029d66410d457b05`.

## Outbound echo-test

- Date: 10 November 2026 (the demo labels it at 14:59 Europe/Madrid).
- Direction: outbound test call on the same +34 number, to an automated echo-test line, recorded voice.
- Duration in metadata: 27.0 seconds.
- How it ended, as recorded: a duration limit, not an error. Errors listed: none.
- Latency fields stored on this one call:
  - WebSocket: 1.015 s (median field; the underlying list in metadata has a single value).
  - RTP: 1.02 s (median field; likewise a single value).
- These two figures are therefore **n = 1**, on an automated echo line. They are not an average and not a production SLA.
- Far-end audio on this test is the echo-test prompt. It is not published here.

Origin metadata SHA-256 (file kept outside this repository): `cbb22bce6b0b142bf8bcc7a18b022f5fe6007a9f40ecfd16132fbd1144751f68`.
