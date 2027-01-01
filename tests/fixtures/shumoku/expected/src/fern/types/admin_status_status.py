

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AdminStatusStatus(enum.StrEnum):
    OK = "ok"
    DEGRADED = "degraded"

    def visit(self, ok: typing.Callable[[], T_Result], degraded: typing.Callable[[], T_Result]) -> T_Result:
        if self is AdminStatusStatus.OK:
            return ok()
        if self is AdminStatusStatus.DEGRADED:
            return degraded()
