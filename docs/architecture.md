# Architecture

This page is a public description of how Doki is put together. It names public interfaces and product roles. It does not describe internal host names, ports, or deployment paths.

## Call path

A caller dials the Spanish (+34) number. A SIP trunk delivers the call to [xAI Direct SIP](https://docs.x.ai/developers/model-capabilities/audio/speech-to-speech/sip). xAI notifies Doki with a signed `realtime.call.incoming` webhook. Doki then opens a Speech-to-Speech WebSocket for that `call_id`, updates the session (voice, language, tools) and speaks with the caller.

Outbound calls use the same voice session model, in the other direction: Doki places the call through the trunk and joins a Grok realtime session once the far end is ringing or answered.

```mermaid
sequenceDiagram
  participant C as Caller
  participant T as SIP trunk
  participant X as xAI SIP and realtime voice
  participant D as Doki session
  participant R as Reasoning model
  participant O as Owner notice or app
  C->>T: PSTN call
  T->>X: SIP (TLS where available)
  X->>D: signed incoming-call webhook
  D->>X: WebSocket session for the call
  X-->>C: spoken audio
  C-->>X: spoken audio
  opt Mid-call consult (blocking on the live path today)
    D->>R: question
    R-->>D: result
  end
  D->>O: rules-based text notice
```

## Codecs

xAI's SIP documentation lists three codecs for the telephone leg: G.711 μ-law (PCMU), G.711 A-law (PCMA), and G.722. Opus is not listed for SIP. The audio format on the WebSocket is separate from the codec negotiated on the call.

The current trunk's official materials list G.711 A-law and μ-law, G.729, GSM and Speex. They do not list G.722 or Opus. Until a measured end-to-end G.722 call exists, Doki does not claim HD audio. G.711 is the working assumption for telephony quality today.

## Voice and language

Live calls use Grok realtime voice, currently `grok-voice-latest`, speaking Spanish (Spain). Doki identifies itself as an AI in the first inbound sentence.

Work on a more natural speaking style (prompt, pacing, and mid-call behaviour) has been studied on recorded and synthesized samples. Those changes are **not** described here as already applied to the live path.

## Reasoning supervisor

Some turns need more than a spoken reflex: looking up a fact, comparing two appointment slots, deciding whether a request is allowed. Doki can send that work to an xAI reasoning model.

On the live path, that consult is **blocking**: the voice turn waits, which can leave a gap of several seconds. A proposed design, still under evaluation and not applied on the live path, is:

1. Speak a short bridge phrase immediately.
2. Run the consult in the background, and keep listening to the caller.
3. When the result arrives, wait until nobody is talking, then apply a **context guard**: if the question is still live, say the answer in one sentence; if the caller changed the subject or already resolved it, do not read the stale result out. The guard runs as response instructions, never as a caller turn.
4. Only one consult is in flight at a time; a newer one cancels the previous. If the call ends, the consult is cancelled and nothing further is spoken.

No timing or success-rate figures are claimed for this design yet.

An illustrative sketch is in [`../examples/context_guard.py`](../examples/context_guard.py). It is not the production session code.

## Memory and notices

What has been shown so far is recognition of a saved contact (a lookup of a known name), implemented and exercised in a lab simulation. That is not a claim of a retained conversational history, and there is not yet a published real-call recording that shows it in use.

After hang-up, a rules-based watcher writes a short owner notice (for example duration, how the call ended, turn counts, a reference). That path does not call a model and does not incur model cost. A fuller transcript and audio, when they are kept, stay in protected local storage and are not part of this repository.

## Owner app

The owner app is an installable progressive web app, written in TypeScript. In its mock mode it can show a live-looking call, mid-call cards, history, contacts, memory and rules, using fictional local data and no network. A live HTTP and WebSocket contract has been designed so the app can follow a real call and answer a mid-call question without blocking the audio loop (the call engine must not wait on the app).

That live adapter is **not yet connected** to the production call engine. Mid-call cards in the demo video are scripted. The contract's default deadline for a mid-call card is 25 seconds; if the owner does not answer, the intended fallback is safe: Doki must not confirm and must not invent a choice.

## What this page does not describe

Internal network topology, host names, ports, certificate paths, and the exact cutover procedure for moving the inbound receiver onto a cloud VM are omitted on purpose. The application text states that the cloud cutover rehearsal is still pending.
