

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2CoreEmployeesIdTerminateRequestTerminationReasonType(enum.StrEnum):
    COMPANY = "company"
    EMPLOYEE = "employee"
    OTHERS = "others"

    def visit(
        self,
        company: typing.Callable[[], T_Result],
        employee: typing.Callable[[], T_Result],
        others: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV2CoreEmployeesIdTerminateRequestTerminationReasonType.COMPANY:
            return company()
        if self is PostV2CoreEmployeesIdTerminateRequestTerminationReasonType.EMPLOYEE:
            return employee()
        if self is PostV2CoreEmployeesIdTerminateRequestTerminationReasonType.OTHERS:
            return others()
