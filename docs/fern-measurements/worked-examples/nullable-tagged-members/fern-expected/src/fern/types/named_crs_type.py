

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NamedCrsType(enum.StrEnum):
    NAME = "Name"

    def visit(self, name: typing.Callable[[], T_Result]) -> T_Result:
        if self is NamedCrsType.NAME:
            return name()
