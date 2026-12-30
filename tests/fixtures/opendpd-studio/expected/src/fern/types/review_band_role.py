

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReviewBandRole(enum.StrEnum):
    MAIN = "main"
    ADJACENT = "adjacent"
    SUBCHANNEL = "subchannel"

    def visit(
        self,
        main: typing.Callable[[], T_Result],
        adjacent: typing.Callable[[], T_Result],
        subchannel: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ReviewBandRole.MAIN:
            return main()
        if self is ReviewBandRole.ADJACENT:
            return adjacent()
        if self is ReviewBandRole.SUBCHANNEL:
            return subchannel()
