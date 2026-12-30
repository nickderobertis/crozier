

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaxOrderResponseResult(enum.StrEnum):
    SUCCESS = "success"

    def visit(self, success: typing.Callable[[], T_Result]) -> T_Result:
        if self is MaxOrderResponseResult.SUCCESS:
            return success()
