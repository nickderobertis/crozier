

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PayrollCompensationsRequestCompensationType(enum.StrEnum):
    FIXED = "fixed"
    UP_TO = "up_to"

    def visit(self, fixed: typing.Callable[[], T_Result], up_to: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostV1PayrollCompensationsRequestCompensationType.FIXED:
            return fixed()
        if self is PostV1PayrollCompensationsRequestCompensationType.UP_TO:
            return up_to()
