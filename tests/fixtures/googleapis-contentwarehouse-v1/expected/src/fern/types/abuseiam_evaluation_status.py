

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamEvaluationStatus(enum.StrEnum):
    OK = "OK"
    ERROR = "ERROR"

    def visit(self, ok: typing.Callable[[], T_Result], error: typing.Callable[[], T_Result]) -> T_Result:
        if self is AbuseiamEvaluationStatus.OK:
            return ok()
        if self is AbuseiamEvaluationStatus.ERROR:
            return error()
