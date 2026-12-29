

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateAlertType(enum.StrEnum):
    """
    Type of alert
    """

    LATENCY = "latency"
    EVAL_SET = "evalSet"

    def visit(self, latency: typing.Callable[[], T_Result], eval_set: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateAlertType.LATENCY:
            return latency()
        if self is CreateAlertType.EVAL_SET:
            return eval_set()
