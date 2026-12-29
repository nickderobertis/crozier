

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportOptionsGroupMode(enum.StrEnum):
    REPLACE = "replace"
    APPEND = "append"

    def visit(self, replace: typing.Callable[[], T_Result], append: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImportOptionsGroupMode.REPLACE:
            return replace()
        if self is ImportOptionsGroupMode.APPEND:
            return append()
