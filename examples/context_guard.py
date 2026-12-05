"""Illustrative mid-call consult with a context guard.

This is a teaching sketch for the Doki presentation repository.
It is not the production call session, it does not talk to any API,
and it is not a patch against the live system.

Idea:
  1. Say a short bridge phrase immediately.
  2. Run the consult in the background while the caller may still speak.
  3. When the result arrives, ask a guard: is the original question
     still the thing the caller is talking about?
  4. Only then speak the answer. If the caller changed the subject
     or already resolved it, stay silent about the stale result.
  5. A newer consult cancels the previous one.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Optional


class GuardVerdict(Enum):
    STILL_RELEVANT = "still_relevant"
    TOPIC_CHANGED = "topic_changed"
    ALREADY_RESOLVED = "already_resolved"


@dataclass
class Consult:
    question: str
    result: str
    cancelled: bool = False


@dataclass
class CallTurn:
    """A toy in-memory call, enough to show the guard."""

    spoken: list[str] = field(default_factory=list)
    latest_caller: str = ""
    in_flight: Optional[Consult] = None

    def hear(self, text: str) -> None:
        self.latest_caller = text.strip()

    def say(self, text: str) -> None:
        self.spoken.append(text)

    def start_consult(self, question: str, lookup: Callable[[str], str]) -> Consult:
        if self.in_flight is not None:
            self.in_flight.cancelled = True
        self.say("Un momento, lo miro.")
        consult = Consult(question=question, result=lookup(question))
        self.in_flight = consult
        return consult

    def finish_consult(
        self,
        consult: Consult,
        decide: Callable[[Consult, str], GuardVerdict],
    ) -> GuardVerdict:
        if consult.cancelled:
            return GuardVerdict.TOPIC_CHANGED
        if consult is not self.in_flight:
            return GuardVerdict.TOPIC_CHANGED
        verdict = decide(consult, self.latest_caller)
        if verdict is GuardVerdict.STILL_RELEVANT:
            self.say(consult.result)
        # Otherwise: do not read the stale result out.
        self.in_flight = None
        return verdict


def default_guard(consult: Consult, latest_caller: str) -> GuardVerdict:
    """A tiny stand-in for the model-side guard.

    Production would send the question, the result and the latest
    caller turn to the realtime session, and ask it to speak one
    sentence only if the result is still relevant. This function
    only shows the three outcomes with deliberate, readable rules.
    """
    said = latest_caller.lower()
    if not said:
        return GuardVerdict.STILL_RELEVANT
    if any(word in said for word in ("da igual", "no hace falta", "ya está")):
        return GuardVerdict.ALREADY_RESOLVED
    if any(word in said for word in ("otra cosa", "en realidad", "mejor no")):
        return GuardVerdict.TOPIC_CHANGED
    question = consult.question.lower()
    keywords = {w for w in question.replace("¿", " ").replace("?", " ").split() if len(w) > 3}
    keywords.update({"jueves", "viernes", "hueco", "hora", "horario"})
    if keywords and not any(w in said for w in keywords):
        # Caller has moved on to something that shares no keyword with the question.
        if len(said.split()) >= 4:
            return GuardVerdict.TOPIC_CHANGED
    return GuardVerdict.STILL_RELEVANT


def _demo() -> None:
    def lookup(_question: str) -> str:
        return "El jueves a las 17:30 sigue libre."

    # 1) The question is still live.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hear("Sí, el jueves, si puede ser.")
    assert call.finish_consult(consult, default_guard) is GuardVerdict.STILL_RELEVANT
    assert call.spoken[-1] == "El jueves a las 17:30 sigue libre."

    # 2) The caller changes the subject while the consult is in flight.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hear("En realidad era otra cosa: ¿me podéis llamar mañana?")
    assert call.finish_consult(consult, default_guard) is GuardVerdict.TOPIC_CHANGED
    assert "17:30" not in "".join(call.spoken)

    # 3) The caller already resolves it.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hear("Da igual, ya está apuntado, no hace falta.")
    assert call.finish_consult(consult, default_guard) is GuardVerdict.ALREADY_RESOLVED
    assert "17:30" not in "".join(call.spoken)

    print("context_guard demo: three outcomes behave as documented.")


if __name__ == "__main__":
    _demo()
