

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunChangeHeld(enum.StrEnum):
    """
    Why the change waits whatever the review mode: `yours`, a memory the person wrote.
    """

    YOURS = "yours"

    def visit(self, yours: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunChangeHeld.YOURS:
            return yours()
