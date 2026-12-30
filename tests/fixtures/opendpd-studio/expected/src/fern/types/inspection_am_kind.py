

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InspectionAmKind(enum.StrEnum):
    AM = "am"

    def visit(self, am: typing.Callable[[], T_Result]) -> T_Result:
        if self is InspectionAmKind.AM:
            return am()
