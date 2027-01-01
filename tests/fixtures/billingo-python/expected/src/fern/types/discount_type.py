

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DiscountType(enum.StrEnum):
    PERCENT = "percent"

    def visit(self, percent: typing.Callable[[], T_Result]) -> T_Result:
        if self is DiscountType.PERCENT:
            return percent()
