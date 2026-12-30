

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LineMapEntityType(enum.StrEnum):
    VIRTUAL_WALL = "virtual_wall"

    def visit(self, virtual_wall: typing.Callable[[], T_Result]) -> T_Result:
        if self is LineMapEntityType.VIRTUAL_WALL:
            return virtual_wall()
