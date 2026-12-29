

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubaccountsResponseResult(enum.StrEnum):
    """
    Possible values for the result of the request
    """

    SUCCESS = "success"

    def visit(self, success: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubaccountsResponseResult.SUCCESS:
            return success()
