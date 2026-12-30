

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProfileRequestMaxDurationZero(enum.StrEnum):
    OFF = "off"

    def visit(self, off: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProfileRequestMaxDurationZero.OFF:
            return off()
