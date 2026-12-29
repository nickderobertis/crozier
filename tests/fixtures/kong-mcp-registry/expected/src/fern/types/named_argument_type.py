

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NamedArgumentType(enum.StrEnum):
    NAMED = "named"

    def visit(self, named: typing.Callable[[], T_Result]) -> T_Result:
        if self is NamedArgumentType.NAMED:
            return named()
