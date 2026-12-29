

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SearchMode(enum.StrEnum):
    LITERAL = "literal"

    def visit(self, literal: typing.Callable[[], T_Result]) -> T_Result:
        if self is SearchMode.LITERAL:
            return literal()
