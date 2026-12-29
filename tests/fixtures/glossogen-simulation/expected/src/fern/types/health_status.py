

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthStatus(enum.StrEnum):
    """
    Health check status values.
    """

    OK = "ok"

    def visit(self, ok: typing.Callable[[], T_Result]) -> T_Result:
        if self is HealthStatus.OK:
            return ok()
