

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProjectRateLimitListResponseObject(enum.StrEnum):
    LIST = "list"

    def visit(self, list_: typing.Callable[[], T_Result]) -> T_Result:
        if self is ProjectRateLimitListResponseObject.LIST:
            return list_()
