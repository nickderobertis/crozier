

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV1PayrollContractVersionsRequestSalaryFrequency(enum.StrEnum):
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
        if self is PostV1PayrollContractVersionsRequestSalaryFrequency.YEARLY:
            return yearly()
        if self is PostV1PayrollContractVersionsRequestSalaryFrequency.MONTHLY:
            return monthly()
        if self is PostV1PayrollContractVersionsRequestSalaryFrequency.WEEKLY:
            return weekly()
        if self is PostV1PayrollContractVersionsRequestSalaryFrequency.HOURLY:
            return hourly()
        if self is PostV1PayrollContractVersionsRequestSalaryFrequency.DAILY:
            return daily()
