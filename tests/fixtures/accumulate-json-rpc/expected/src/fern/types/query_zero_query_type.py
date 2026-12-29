

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryZeroQueryType(enum.StrEnum):
    DEFAULT = "default"

    def visit(self, default: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryZeroQueryType.DEFAULT:
            return default()
