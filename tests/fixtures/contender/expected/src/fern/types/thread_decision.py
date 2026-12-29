

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThreadDecision(enum.StrEnum):
    """
    The owner's verdict on one review finding (ADR 0013). Lives here, NOT in `common.py`, so it
    doesn't collide with the Gatekeeper's `Decision` (`pass`/`borderline`/`reject`).
    """

    ACCEPTED = "accepted"
    REJECTED = "rejected"

    def visit(self, accepted: typing.Callable[[], T_Result], rejected: typing.Callable[[], T_Result]) -> T_Result:
        if self is ThreadDecision.ACCEPTED:
            return accepted()
        if self is ThreadDecision.REJECTED:
            return rejected()
