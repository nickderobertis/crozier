

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdminStatus(enum.StrEnum):
    VERIFIED = "verified"

    def visit(self, verified: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdminStatus.VERIFIED:
            return verified()
