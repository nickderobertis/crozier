

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EditOrderResponseResult(enum.StrEnum):
    """
    The result of the cancellation operation. Always "success".
    """

    SUCCESS = "success"

    def visit(self, success: typing.Callable[[], T_Result]) -> T_Result:
        if self is EditOrderResponseResult.SUCCESS:
            return success()
