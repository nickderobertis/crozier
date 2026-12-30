

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ShareState(enum.StrEnum):
    LIVE = "live"
    SUSPENDED = "suspended"

    def visit(self, live: typing.Callable[[], T_Result], suspended: typing.Callable[[], T_Result]) -> T_Result:
        if self is ShareState.LIVE:
            return live()
        if self is ShareState.SUSPENDED:
            return suspended()
