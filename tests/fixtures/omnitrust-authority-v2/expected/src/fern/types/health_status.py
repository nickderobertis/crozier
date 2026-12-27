

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HealthStatus(enum.StrEnum):
    OK = "ok"
    NOK = "nok"
    UNKNOWN = "unknown"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        nok: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is HealthStatus.OK:
            return ok()
        if self is HealthStatus.NOK:
            return nok()
        if self is HealthStatus.UNKNOWN:
            return unknown()
