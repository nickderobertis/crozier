

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProofPageLanguageDirection(enum.StrEnum):
    """
    left-to-right or right-to-left
    """

    RTL = "RTL"
    LTR = "LTR"

    def visit(self, rtl: typing.Callable[[], T_Result], ltr: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProofPageLanguageDirection.RTL:
            return rtl()
        if self is ProofPageLanguageDirection.LTR:
            return ltr()
