

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class QueryTwoQueryType(enum.StrEnum):
    DATA = "data"

    def visit(self, data: typing.Callable[[], T_Result]) -> T_Result:
        if self is QueryTwoQueryType.DATA:
            return data()
