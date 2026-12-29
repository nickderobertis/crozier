

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DeleteDemoModeDataTypeRequestType(enum.StrEnum):
    EMPLOYEE = "employee"
    ATTENDANCE = "attendance"
    TIMESHEET = "timesheet"
    LEAVE = "leave"
    PAYROLL = "payroll"
    CLIENT = "client"
    PROJECT = "project"

    def visit(
        self,
        employee: typing.Callable[[], T_Result],
        attendance: typing.Callable[[], T_Result],
        timesheet: typing.Callable[[], T_Result],
        leave: typing.Callable[[], T_Result],
        payroll: typing.Callable[[], T_Result],
        client: typing.Callable[[], T_Result],
        project: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeleteDemoModeDataTypeRequestType.EMPLOYEE:
            return employee()
        if self is DeleteDemoModeDataTypeRequestType.ATTENDANCE:
            return attendance()
        if self is DeleteDemoModeDataTypeRequestType.TIMESHEET:
            return timesheet()
        if self is DeleteDemoModeDataTypeRequestType.LEAVE:
            return leave()
        if self is DeleteDemoModeDataTypeRequestType.PAYROLL:
            return payroll()
        if self is DeleteDemoModeDataTypeRequestType.CLIENT:
            return client()
        if self is DeleteDemoModeDataTypeRequestType.PROJECT:
            return project()
