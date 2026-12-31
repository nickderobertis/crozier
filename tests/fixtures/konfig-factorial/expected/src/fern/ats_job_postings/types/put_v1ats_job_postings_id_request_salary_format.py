

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1AtsJobPostingsIdRequestSalaryFormat(enum.StrEnum):
    RANGE = "range"
    FIXED_AMOUNT = "fixed_amount"

    def visit(self, range: typing.Callable[[], T_Result], fixed_amount: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutV1AtsJobPostingsIdRequestSalaryFormat.RANGE:
            return range()
        if self is PutV1AtsJobPostingsIdRequestSalaryFormat.FIXED_AMOUNT:
            return fixed_amount()
