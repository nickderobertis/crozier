

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResultEnum(enum.StrEnum):
    """
    * `success` - success
    * `failure` - failure
    * `incomplete` - incomplete
    """

    SUCCESS = "success"
    FAILURE = "failure"
    INCOMPLETE = "incomplete"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
        incomplete: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResultEnum.SUCCESS:
            return success()
        if self is ResultEnum.FAILURE:
            return failure()
        if self is ResultEnum.INCOMPLETE:
            return incomplete()
