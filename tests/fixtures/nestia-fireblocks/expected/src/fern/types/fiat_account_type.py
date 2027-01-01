

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FiatAccountType(enum.StrEnum):
    BLINC = "BLINC"

    def visit(self, blinc: typing.Callable[[], T_Result]) -> T_Result:
        if self is FiatAccountType.BLINC:
            return blinc()
