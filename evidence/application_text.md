Project: Doki — an AI phone assistant built on Grok's realtime voice

Built within one X unified subscription
Doki runs on the xAI API end to end — Grok realtime voice and Grok reasoning models — and is being developed by a team of Grok Bot agents (engineering, QA, operations, review), all within one X unified subscription. The Spanish (+34) number is provided by a telephony carrier; that carrier is not part of xAI.

What I'm building
Doki answers and places real phone calls on a Spanish (+34) number, using Grok realtime voice over SIP. It can recognize a saved contact (tested in simulation, not yet on a real call), ask its owner before it commits during a call, and then tell the owner what happened.

What the video shows
- A real inbound recording from 10 November 2026, in which Doki identifies itself as an AI in the first sentence, labeled REAL CALL · recorded voice and xAI realtime voice over SIP · +34.
- A simulated two-sided call, in natural order: Doki picks up and greets with the same opening used in production, a fictional synthetic caller leaves a message, and Doki replies without introducing herself again, using the live Grok realtime voice engine. It is labeled Simulated call · live Doki voice engine · synthetic caller — not a real phone call.
- Recognition of a saved contact, in a labeled lab simulation: Doki greets a known fictional contact by name and takes a callback request. Voices are synthesized. This shows contact lookup, not a retained conversational history, and it has not yet been shown on a real call.
- A mid-call question to the owner, shown as a scripted app demo and labeled SIMULATED and in progress — not a live booking. The owner chooses a slot; Doki confirms it to the caller.
- After the call, shown one screen at a time: a real rules-based text notice (no AI, no cost), then a simulated spoken summary of the scripted clinic appointment.

What already works
- Real inbound and outbound calls on a +34 number through Grok realtime voice over SIP.
- A rules-based post-call notice written without a model.

Tested in simulation (not yet on a real call)
- Recognition of a saved contact, implemented and tested in simulation (shown as a labeled lab scene in the video; not yet shown on a real call).
- The live voice engine answering a two-sided simulated call in natural order (Doki greets first, synthetic caller, production prompt and voice; not a real telephone call).

In progress
- The owner app with live call cards and mid-call questions (the card in the video is scripted).
- Moving inbound calls fully to a cloud VM (rehearsal still pending; this is not claimed as already running).

Links
- Presentation repository (GitHub): https://github.com/marcilladiazyolanda-dotcom/doki-phone-assistant

Why Grok for Builders
Doki is a real-world use of the Grok API and Grok Voice over SIP for Spanish telephony, with production operations. Higher limits and earlier access to voice and agent features would let me finish the personal phase, which means two concrete things: the owner app with live call cards and mid-call questions, and moving inbound calls fully to a cloud VM. In return I can give detailed feedback on Grok Voice over SIP and on running Grok in production telephony.
