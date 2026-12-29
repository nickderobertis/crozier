

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AaaaType(enum.StrEnum):
    AAAA = "AAAA"

    def visit(self, aaaa: typing.Callable[[], T_Result]) -> T_Result:
        if self is AaaaType.AAAA:
            return aaaa()
