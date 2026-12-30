

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SiprecSessionViewDataMode(enum.StrEnum):
    """
    Data mode of the most recently applied metadata document (RFC 7865 §6.1).
    """

    COMPLETE = "complete"
    PARTIAL = "partial"

    def visit(self, complete: typing.Callable[[], T_Result], partial: typing.Callable[[], T_Result]) -> T_Result:
        if self is SiprecSessionViewDataMode.COMPLETE:
            return complete()
        if self is SiprecSessionViewDataMode.PARTIAL:
            return partial()
