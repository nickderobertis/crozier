

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RaiseVolumeRequest(enum.StrEnum):
    QUIET = "quiet"
    LOUD = "loud"

    def visit(self, quiet: typing.Callable[[], T_Result], loud: typing.Callable[[], T_Result]) -> T_Result:
        if self is RaiseVolumeRequest.QUIET:
            return quiet()
        if self is RaiseVolumeRequest.LOUD:
            return loud()
