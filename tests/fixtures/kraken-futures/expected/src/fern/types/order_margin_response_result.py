

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderMarginResponseResult(enum.StrEnum):
    SUCCESS = "success"

    def visit(self, success: typing.Callable[[], T_Result]) -> T_Result:
        if self is OrderMarginResponseResult.SUCCESS:
            return success()
