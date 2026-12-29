

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckStageFlow(enum.StrEnum):
    SEARCH = "search"
    DISCOVERY = "discovery"

    def visit(self, search: typing.Callable[[], T_Result], discovery: typing.Callable[[], T_Result]) -> T_Result:
        if self is CheckStageFlow.SEARCH:
            return search()
        if self is CheckStageFlow.DISCOVERY:
            return discovery()
