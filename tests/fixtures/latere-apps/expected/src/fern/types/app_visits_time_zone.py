

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppVisitsTimeZone(enum.StrEnum):
    UTC = "UTC"

    def visit(self, utc: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppVisitsTimeZone.UTC:
            return utc()
