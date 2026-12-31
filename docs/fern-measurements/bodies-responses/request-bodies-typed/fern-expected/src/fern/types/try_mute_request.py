

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TryMuteRequest(enum.StrEnum):
    QUIET = "quiet"
    LOUD = "loud"

    def visit(self, quiet: typing.Callable[[], T_Result], loud: typing.Callable[[], T_Result]) -> T_Result:
        if self is TryMuteRequest.QUIET:
            return quiet()
        if self is TryMuteRequest.LOUD:
            return loud()
