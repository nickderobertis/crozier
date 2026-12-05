

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UsageResponseObject(enum.StrEnum):
    PAGE = "page"

    def visit(self, page: typing.Callable[[], T_Result]) -> T_Result:
        if self is UsageResponseObject.PAGE:
            return page()
