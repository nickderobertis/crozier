

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SetMuteRequest(enum.StrEnum):
    QUIET = "quiet"
    LOUD = "loud"

    def visit(self, quiet: typing.Callable[[], T_Result], loud: typing.Callable[[], T_Result]) -> T_Result:
        if self is SetMuteRequest.QUIET:
            return quiet()
        if self is SetMuteRequest.LOUD:
            return loud()
