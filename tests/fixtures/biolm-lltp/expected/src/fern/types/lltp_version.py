

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LltpVersion(enum.StrEnum):
    """
    LLTP protocol version
    """

    ZERO1 = "0.1"

    def visit(self, zero1: typing.Callable[[], T_Result]) -> T_Result:
        if self is LltpVersion.ZERO1:
            return zero1()
