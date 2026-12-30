

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LiveOverviewStateStatus(enum.StrEnum):
    READY = "ready"
    GENERATING = "generating"
    MISSING = "missing"

    def visit(
        self,
        ready: typing.Callable[[], T_Result],
        generating: typing.Callable[[], T_Result],
        missing: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is LiveOverviewStateStatus.READY:
            return ready()
        if self is LiveOverviewStateStatus.GENERATING:
            return generating()
        if self is LiveOverviewStateStatus.MISSING:
            return missing()
