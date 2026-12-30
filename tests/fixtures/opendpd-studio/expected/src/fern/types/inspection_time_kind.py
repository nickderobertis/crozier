

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionTimeKind(enum.StrEnum):
    TIME = "time"

    def visit(self, time: typing.Callable[[], T_Result]) -> T_Result:
        if self is InspectionTimeKind.TIME:
            return time()
