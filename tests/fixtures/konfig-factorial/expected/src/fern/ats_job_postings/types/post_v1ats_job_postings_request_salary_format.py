

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1AtsJobPostingsRequestSalaryFormat(enum.StrEnum):
    RANGE = "range"
    FIXED_AMOUNT = "fixed_amount"

    def visit(self, range: typing.Callable[[], T_Result], fixed_amount: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostV1AtsJobPostingsRequestSalaryFormat.RANGE:
            return range()
        if self is PostV1AtsJobPostingsRequestSalaryFormat.FIXED_AMOUNT:
            return fixed_amount()
