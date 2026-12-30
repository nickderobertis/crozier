

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertKind(enum.StrEnum):
    LEVEL = "level"
    RISE = "rise"
    STALE = "stale"

    def visit(
        self,
        level: typing.Callable[[], T_Result],
        rise: typing.Callable[[], T_Result],
        stale: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AlertKind.LEVEL:
            return level()
        if self is AlertKind.RISE:
            return rise()
        if self is AlertKind.STALE:
            return stale()
