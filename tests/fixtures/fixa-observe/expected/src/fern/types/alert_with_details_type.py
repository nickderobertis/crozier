

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AlertWithDetailsType(enum.StrEnum):
    LATENCY = "latency"
    EVAL_SET = "evalSet"

    def visit(self, latency: typing.Callable[[], T_Result], eval_set: typing.Callable[[], T_Result]) -> T_Result:
        if self is AlertWithDetailsType.LATENCY:
            return latency()
        if self is AlertWithDetailsType.EVAL_SET:
            return eval_set()
