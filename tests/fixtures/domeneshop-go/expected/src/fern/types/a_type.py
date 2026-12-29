

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AType(enum.StrEnum):
    A = "A"

    def visit(self, a: typing.Callable[[], T_Result]) -> T_Result:
        if self is AType.A:
            return a()
