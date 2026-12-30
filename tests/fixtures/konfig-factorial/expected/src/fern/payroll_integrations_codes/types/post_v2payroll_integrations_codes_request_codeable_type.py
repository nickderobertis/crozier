

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostV2PayrollIntegrationsCodesRequestCodeableType(enum.StrEnum):
    COMPANY = "Company"
    EMPLOYEE = "Employee"
    COMPANY_CODE_ENABLED = "CompanyCodeEnabled"
    COMPANY_DB_FILE = "CompanyDbFile"
    LEGAL_ENTITY = "LegalEntity"
    COMPANY_TENTANT_ID = "CompanyTentantId"
    WORKPLACE_CODE_ENABLED = "WorkplaceCodeEnabled"
    CONTRACTS_COMPENSATIONS_TAXONOMY = "ContractsCompensationsTaxonomy"
    TIMEOFF_LEAVE_TYPE = "TimeoffLeaveType"
    LOCATION = "Location"
    BOOKKEPER = "Bookkeper"
    VALID_FROM = "ValidFrom"

    def visit(
        self,
        company: typing.Callable[[], T_Result],
        employee: typing.Callable[[], T_Result],
        company_code_enabled: typing.Callable[[], T_Result],
        company_db_file: typing.Callable[[], T_Result],
        legal_entity: typing.Callable[[], T_Result],
        company_tentant_id: typing.Callable[[], T_Result],
        workplace_code_enabled: typing.Callable[[], T_Result],
        contracts_compensations_taxonomy: typing.Callable[[], T_Result],
        timeoff_leave_type: typing.Callable[[], T_Result],
        location: typing.Callable[[], T_Result],
        bookkeper: typing.Callable[[], T_Result],
        valid_from: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY:
            return company()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.EMPLOYEE:
            return employee()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY_CODE_ENABLED:
            return company_code_enabled()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY_DB_FILE:
            return company_db_file()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.LEGAL_ENTITY:
            return legal_entity()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.COMPANY_TENTANT_ID:
            return company_tentant_id()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.WORKPLACE_CODE_ENABLED:
            return workplace_code_enabled()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.CONTRACTS_COMPENSATIONS_TAXONOMY:
            return contracts_compensations_taxonomy()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.TIMEOFF_LEAVE_TYPE:
            return timeoff_leave_type()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.LOCATION:
            return location()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.BOOKKEPER:
            return bookkeper()
        if self is PostV2PayrollIntegrationsCodesRequestCodeableType.VALID_FROM:
            return valid_from()
