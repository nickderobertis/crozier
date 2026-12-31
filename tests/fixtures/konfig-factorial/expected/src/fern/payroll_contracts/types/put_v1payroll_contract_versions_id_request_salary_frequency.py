

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutV1PayrollContractVersionsIdRequestSalaryFrequency(enum.StrEnum):
    YEARLY = "yearly"
    MONTHLY = "monthly"
    WEEKLY = "weekly"
    HOURLY = "hourly"
    DAILY = "daily"

    def visit(
        self,
        yearly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        weekly: typing.Callable[[], T_Result],
        hourly: typing.Callable[[], T_Result],
        daily: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PutV1PayrollContractVersionsIdRequestSalaryFrequency.YEARLY:
            return yearly()
        if self is PutV1PayrollContractVersionsIdRequestSalaryFrequency.MONTHLY:
            return monthly()
        if self is PutV1PayrollContractVersionsIdRequestSalaryFrequency.WEEKLY:
            return weekly()
        if self is PutV1PayrollContractVersionsIdRequestSalaryFrequency.HOURLY:
            return hourly()
        if self is PutV1PayrollContractVersionsIdRequestSalaryFrequency.DAILY:
            return daily()
