

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CompensationCompensationType(enum.StrEnum):
    FIXED = "fixed"
    UP_TO = "up_to"

    def visit(self, fixed: typing.Callable[[], T_Result], up_to: typing.Callable[[], T_Result]) -> T_Result:
        if self is CompensationCompensationType.FIXED:
            return fixed()
        if self is CompensationCompensationType.UP_TO:
            return up_to()
