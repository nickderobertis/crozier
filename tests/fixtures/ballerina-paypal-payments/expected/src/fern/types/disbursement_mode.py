

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisbursementMode(enum.StrEnum):
    """
    The funds that are held on behalf of the merchant.
    """

    INSTANT = "INSTANT"
    DELAYED = "DELAYED"

    def visit(self, instant: typing.Callable[[], T_Result], delayed: typing.Callable[[], T_Result]) -> T_Result:
        if self is DisbursementMode.INSTANT:
            return instant()
        if self is DisbursementMode.DELAYED:
            return delayed()
