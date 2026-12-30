

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ArrayProjectionCategoricalDtype(enum.StrEnum):
    STRING = "string"

    def visit(self, string: typing.Callable[[], T_Result]) -> T_Result:
        if self is ArrayProjectionCategoricalDtype.STRING:
            return string()
