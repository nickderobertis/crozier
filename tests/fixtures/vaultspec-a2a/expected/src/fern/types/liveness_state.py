

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LivenessState(enum.StrEnum):
    """
    Minimal process-liveness fact: the gateway answered, or it did not.

    This is the only fact an unauthenticated caller ever observes. It proves
    neither ownership nor readiness and discloses no product state.
    """

    ALIVE = "alive"
    NOT_ALIVE = "not_alive"

    def visit(self, alive: typing.Callable[[], T_Result], not_alive: typing.Callable[[], T_Result]) -> T_Result:
        if self is LivenessState.ALIVE:
            return alive()
        if self is LivenessState.NOT_ALIVE:
            return not_alive()
