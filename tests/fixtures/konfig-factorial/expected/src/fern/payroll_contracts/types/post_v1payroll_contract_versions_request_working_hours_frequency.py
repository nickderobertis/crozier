

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PayrollContractVersionsRequestWorkingHoursFrequency(enum.StrEnum):
    WEEK = "week"
    DAY = "day"
    MONTH = "month"
    YEAR = "year"

    def visit(
        self,
        week: typing.Callable[[], T_Result],
        day: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV1PayrollContractVersionsRequestWorkingHoursFrequency.WEEK:
            return week()
        if self is PostV1PayrollContractVersionsRequestWorkingHoursFrequency.DAY:
            return day()
        if self is PostV1PayrollContractVersionsRequestWorkingHoursFrequency.MONTH:
            return month()
        if self is PostV1PayrollContractVersionsRequestWorkingHoursFrequency.YEAR:
            return year()
