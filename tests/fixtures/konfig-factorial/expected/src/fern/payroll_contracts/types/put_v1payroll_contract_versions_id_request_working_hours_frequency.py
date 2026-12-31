

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency(enum.StrEnum):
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
        if self is PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency.WEEK:
            return week()
        if self is PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency.DAY:
            return day()
        if self is PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency.MONTH:
            return month()
        if self is PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency.YEAR:
            return year()
