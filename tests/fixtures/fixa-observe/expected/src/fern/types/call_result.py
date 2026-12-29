

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallResult(enum.StrEnum):
    """
    the result of the call
    """

    SUCCESS = "success"
    FAILURE = "failure"

    def visit(self, success: typing.Callable[[], T_Result], failure: typing.Callable[[], T_Result]) -> T_Result:
        if self is CallResult.SUCCESS:
            return success()
        if self is CallResult.FAILURE:
            return failure()
