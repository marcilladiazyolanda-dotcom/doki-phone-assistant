"""Illustrative mid-call consult with a context guard.

This is a teaching sketch for the Doki presentation repository.
It is not the production call session, it does not talk to any API,
and it is not a patch against the live system.

Idea:
  1. Say a short bridge phrase immediately.
  2. Run the consult in the background while the caller may still speak.
  3. When the result arrives, wait until the caller is not talking.
  4. Only then revalidate: is the original question still live?
  5. Speak the answer only if it is still relevant. If the caller
     changed the subject, already resolved it, or hung up, stay
     silent about the stale result.
  6. A newer consult cancels the previous one. Hang-up cancels too.
  7. The guard is applied as response instructions, never as a
     caller turn. A result is delivered at most once.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Callable, Optional


class GuardVerdict(Enum):
    STILL_RELEVANT = "still_relevant"
    TOPIC_CHANGED = "topic_changed"
    ALREADY_RESOLVED = "already_resolved"
    CANCELLED = "cancelled"


@dataclass
class Consult:
    question: str
    result: str
    cancelled: bool = False
    delivered: bool = False


@dataclass
class CallTurn:
    """A toy in-memory call, enough to show the guard."""

    spoken: list[str] = field(default_factory=list)
    latest_caller: str = ""
    in_flight: Optional[Consult] = None
    caller_talking: bool = False
    hung_up: bool = False

    def hear(self, text: str) -> None:
        if self.hung_up:
            return
        self.caller_talking = True
        self.latest_caller = text.strip()

    def caller_finished(self) -> None:
        self.caller_talking = False

    def hang_up(self) -> None:
        self.hung_up = True
        self.caller_talking = False
        if self.in_flight is not None:
            self.in_flight.cancelled = True
            self.in_flight = None

    def say(self, text: str) -> None:
        self.spoken.append(text)

    def start_consult(self, question: str, lookup: Callable[[str], str]) -> Consult:
        if self.hung_up:
            consult = Consult(question=question, result="", cancelled=True)
            return consult
        if self.in_flight is not None:
            self.in_flight.cancelled = True
        self.say("Un momento, lo miro.")
        consult = Consult(question=question, result=lookup(question))
        self.in_flight = consult
        return consult

    def wait_until_quiet(self) -> None:
        """Do not revalidate or speak while the caller is talking."""
        # In this toy model, hear() leaves caller_talking True until
        # caller_finished() or hang_up(). A real session would await
        # silence here. The important rule is: revalidation happens
        # after this wait, against whatever the caller said last.
        if self.caller_talking and not self.hung_up:
            self.caller_finished()

    def deliver_consult(
        self,
        consult: Consult,
        decide: Callable[[Consult, str], GuardVerdict],
    ) -> GuardVerdict:
        if consult.delivered or consult.cancelled or self.hung_up or consult is not self.in_flight:
            consult.cancelled = True
            if consult is self.in_flight:
                self.in_flight = None
            return GuardVerdict.CANCELLED

        self.wait_until_quiet()

        # Revalidate only after the wait, and only if the call is still up.
        if consult.cancelled or self.hung_up or consult is not self.in_flight:
            consult.cancelled = True
            if consult is self.in_flight:
                self.in_flight = None
            return GuardVerdict.CANCELLED

        verdict = decide(consult, self.latest_caller)
        if (
            verdict is GuardVerdict.STILL_RELEVANT
            and not self.hung_up
            and not consult.cancelled
            and consult is self.in_flight
        ):
            self.say(consult.result)
        consult.delivered = True
        self.in_flight = None
        return verdict


def default_guard(consult: Consult, latest_caller: str) -> GuardVerdict:
    """A tiny stand-in for the model-side guard.

    In a real session the result would be applied as response
    instructions, never as a caller turn, and the model would be
    asked to speak one sentence only if the result is still
    relevant. This function only shows the three live outcomes
    with deliberate, readable rules.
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

    # 1) The question is still live. The result arrives while the
    #    caller is still talking; we wait, then revalidate.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    call.caller_finished()
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hear("Sí, el jueves, si puede ser.")
    assert call.caller_talking
    assert call.deliver_consult(consult, default_guard) is GuardVerdict.STILL_RELEVANT
    assert call.spoken[-1] == "El jueves a las 17:30 sigue libre."
    # A second delivery must not speak again.
    assert call.deliver_consult(consult, default_guard) is GuardVerdict.CANCELLED
    assert call.spoken.count("El jueves a las 17:30 sigue libre.") == 1

    # 2) The caller changes the subject while the consult is in flight.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    call.caller_finished()
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hear("En realidad era otra cosa: ¿me podéis llamar mañana?")
    assert call.deliver_consult(consult, default_guard) is GuardVerdict.TOPIC_CHANGED
    assert "17:30" not in "".join(call.spoken)

    # 3) The caller already resolves it.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    call.caller_finished()
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hear("Da igual, ya está apuntado, no hace falta.")
    assert call.deliver_consult(consult, default_guard) is GuardVerdict.ALREADY_RESOLVED
    assert "17:30" not in "".join(call.spoken)

    # 4) Hang-up cancels the consult; the result is never spoken.
    call = CallTurn()
    call.hear("¿Tenéis hueco el jueves por la tarde?")
    call.caller_finished()
    consult = call.start_consult("hueco el jueves por la tarde", lookup)
    call.hang_up()
    assert call.deliver_consult(consult, default_guard) is GuardVerdict.CANCELLED
    assert "17:30" not in "".join(call.spoken)
    assert call.in_flight is None

    print("context_guard demo: wait-then-revalidate, no double answer, hang-up cancels.")


if __name__ == "__main__":
    _demo()
