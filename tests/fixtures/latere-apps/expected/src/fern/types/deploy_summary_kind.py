

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeploySummaryKind(enum.StrEnum):
    STATIC = "static"
    SERVICE = "service"

    def visit(self, static: typing.Callable[[], T_Result], service: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeploySummaryKind.STATIC:
            return static()
        if self is DeploySummaryKind.SERVICE:
            return service()
