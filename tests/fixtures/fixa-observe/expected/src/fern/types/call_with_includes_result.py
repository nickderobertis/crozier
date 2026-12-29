

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CallWithIncludesResult(enum.StrEnum):
    """
    Result of the call
    """

    SUCCESS = "success"
    FAILURE = "failure"

    def visit(self, success: typing.Callable[[], T_Result], failure: typing.Callable[[], T_Result]) -> T_Result:
        if self is CallWithIncludesResult.SUCCESS:
            return success()
        if self is CallWithIncludesResult.FAILURE:
            return failure()
