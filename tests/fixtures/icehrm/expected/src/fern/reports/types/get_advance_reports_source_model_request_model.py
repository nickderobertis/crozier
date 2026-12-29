

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetAdvanceReportsSourceModelRequestModel(enum.StrEnum):
    EMPLOYEE = "Employee"
    COMPANY_STRUCTURE = "CompanyStructure"
    EMPLOYMENT_STATUS = "EmploymentStatus"
    JOB_TITLE = "JobTitle"
    LEAVE_TYPE = "LeaveType"
    LEAVE_PERIOD = "LeavePeriod"
    OVERTIME_CATEGORY = "OvertimeCategory"
    PROJECT = "Project"
    CLIENT = "Client"
    ASSET_TYPE = "AssetType"
    EXPENSE_CATEGORY = "ExpenseCategory"
    PAYMENT_METHOD = "PaymentMethod"

    def visit(
        self,
        employee: typing.Callable[[], T_Result],
        company_structure: typing.Callable[[], T_Result],
        employment_status: typing.Callable[[], T_Result],
        job_title: typing.Callable[[], T_Result],
        leave_type: typing.Callable[[], T_Result],
        leave_period: typing.Callable[[], T_Result],
        overtime_category: typing.Callable[[], T_Result],
        project: typing.Callable[[], T_Result],
        client: typing.Callable[[], T_Result],
        asset_type: typing.Callable[[], T_Result],
        expense_category: typing.Callable[[], T_Result],
        payment_method: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetAdvanceReportsSourceModelRequestModel.EMPLOYEE:
            return employee()
        if self is GetAdvanceReportsSourceModelRequestModel.COMPANY_STRUCTURE:
            return company_structure()
        if self is GetAdvanceReportsSourceModelRequestModel.EMPLOYMENT_STATUS:
            return employment_status()
        if self is GetAdvanceReportsSourceModelRequestModel.JOB_TITLE:
            return job_title()
        if self is GetAdvanceReportsSourceModelRequestModel.LEAVE_TYPE:
            return leave_type()
        if self is GetAdvanceReportsSourceModelRequestModel.LEAVE_PERIOD:
            return leave_period()
        if self is GetAdvanceReportsSourceModelRequestModel.OVERTIME_CATEGORY:
            return overtime_category()
        if self is GetAdvanceReportsSourceModelRequestModel.PROJECT:
            return project()
        if self is GetAdvanceReportsSourceModelRequestModel.CLIENT:
            return client()
        if self is GetAdvanceReportsSourceModelRequestModel.ASSET_TYPE:
            return asset_type()
        if self is GetAdvanceReportsSourceModelRequestModel.EXPENSE_CATEGORY:
            return expense_category()
        if self is GetAdvanceReportsSourceModelRequestModel.PAYMENT_METHOD:
            return payment_method()
