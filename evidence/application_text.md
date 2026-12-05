Project: Doki — an AI phone assistant built on Grok's realtime voice

What I'm building
Doki answers and places real phone calls on a Spanish (+34) number, using Grok realtime voice over SIP. It can keep memory per contact (tested in simulation, not yet on a real call), ask its owner before it commits during a call, and then tell the owner what happened.

What the video shows
- Two real recordings from 10 November 2026: an inbound greeting in which Doki identifies itself as an AI in the first sentence, and an outbound test call on the same +34 number. Both are labeled REAL CALL · recorded voice.
- Contact memory, in a labeled lab simulation: Doki greets a known fictional contact by name and takes a callback request. Voices are synthesized.
- A mid-call question to the owner, shown as a scripted app demo and labeled SIMULATED and in progress — not a live booking. The owner chooses a slot; Doki confirms it to the caller.
- After the call: a real rules-based text notice (no AI, no cost) next to a simulated spoken summary of the scripted clinic appointment.

What already works
- Real inbound and outbound calls on a +34 number through Grok realtime voice over SIP.
- A rules-based post-call notice written without a model.

Tested in simulation (not yet on a real call)
- Memory per contact, implemented and tested in simulation (shown as a labeled lab scene in the video; not yet shown on a real call).

In progress
- The owner app with live call cards and mid-call questions (the card in the video is scripted).
- Moving inbound calls fully to a cloud VM (rehearsal still pending; this is not claimed as already running).

Links
- Presentation repository (GitHub): [GITHUB_REPO_URL — to be added when the presentation repository is ready]

Why Grok for Builders
Doki is a real-world use of the Grok API and Grok Voice over SIP for Spanish telephony, with production operations. Higher limits and earlier access to voice and agent features would let me finish the personal phase, which means two concrete things: the owner app with live call cards and mid-call questions, and moving inbound calls fully to a cloud VM. In return I can give detailed feedback on Grok Voice over SIP and on running Grok in production telephony.
