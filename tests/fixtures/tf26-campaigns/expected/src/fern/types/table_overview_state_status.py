

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TableOverviewStateStatus(enum.StrEnum):
    READY = "ready"
    GENERATING = "generating"
    MISSING = "missing"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        generating: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TableOverviewStateStatus.READY:
            return ready()
        if self is TableOverviewStateStatus.GENERATING:
            return generating()
        if self is TableOverviewStateStatus.MISSING:
            return missing()
