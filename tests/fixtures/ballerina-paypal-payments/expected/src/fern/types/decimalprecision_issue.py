

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DecimalprecisionIssue(enum.StrEnum):
    DECIMAL_PRECISION = "DECIMAL_PRECISION"

    def visit(self, decimal_precision: typing.Callable[[], T_Result]) -> T_Result:
        if self is DecimalprecisionIssue.DECIMAL_PRECISION:
            return decimal_precision()
