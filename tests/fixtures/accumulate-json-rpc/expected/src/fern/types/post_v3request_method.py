

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PostV3RequestMethod(enum.StrEnum):
    QUERY = "query"

    def visit(self, query: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostV3RequestMethod.QUERY:
            return query()
