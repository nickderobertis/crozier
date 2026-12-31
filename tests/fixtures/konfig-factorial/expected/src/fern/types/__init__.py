



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .access import Access
    from .api_key import ApiKey
    from .api_key_create import ApiKeyCreate
    from .ats_answer import AtsAnswer
    from .ats_answer_value import AtsAnswerValue
    from .ats_answer_value_byte_size import AtsAnswerValueByteSize
    from .ats_application import AtsApplication
    from .ats_application_cv import AtsApplicationCv
    from .ats_candidate import AtsCandidate
    from .ats_job_posting import AtsJobPosting
    from .ats_message import AtsMessage
    from .ats_question import AtsQuestion
    from .ats_question_question_type import AtsQuestionQuestionType
    from .attendance import Attendance
    from .attendance_half_day import AttendanceHalfDay
    from .attendance_location_type import AttendanceLocationType
    from .break_configuration import BreakConfiguration
    from .break_configurations_for_date import BreakConfigurationsForDate
    from .code import Code
    from .company import Company
    from .company_holiday import CompanyHoliday
    from .company_holiday_half_day import CompanyHolidayHalfDay
    from .compensation import Compensation
    from .compensation_calculation import CompensationCalculation
    from .compensation_compensation_type import CompensationCompensationType
    from .compensation_recurrence import CompensationRecurrence
    from .compensation_unit import CompensationUnit
    from .contract_version import ContractVersion
    from .custom_field import CustomField
    from .custom_field_choice_options import CustomFieldChoiceOptions
    from .custom_field_v2 import CustomFieldV2
    from .custom_field_v2choice_options import CustomFieldV2ChoiceOptions
    from .custom_header import CustomHeader
    from .custom_resource import CustomResource
    from .custom_resource_value import CustomResourceValue
    from .custom_value import CustomValue
    from .custom_value_v2 import CustomValueV2
    from .document import Document
    from .employee import Employee
    from .employee_gender import EmployeeGender
    from .employee_hiring import EmployeeHiring
    from .employee_hiring_base_compensation_type import EmployeeHiringBaseCompensationType
    from .employee_role import EmployeeRole
    from .employee_v2 import EmployeeV2
    from .employee_v2gender import EmployeeV2Gender
    from .employee_webhook import EmployeeWebhook
    from .event import Event
    from .expense import Expense
    from .expense_status import ExpenseStatus
    from .family_situation import FamilySituation
    from .family_situation_civil_status import FamilySituationCivilStatus
    from .folder import Folder
    from .forbidden import Forbidden
    from .hiring_version import HiringVersion
    from .installation_settings import InstallationSettings
    from .installation_settings_data_item import InstallationSettingsDataItem
    from .installation_settings_data_item_additional_compensation_types_item import (
        InstallationSettingsDataItemAdditionalCompensationTypesItem,
    )
    from .installation_settings_data_item_leave_types_item import InstallationSettingsDataItemLeaveTypesItem
    from .leave import Leave
    from .leave_half_day import LeaveHalfDay
    from .leave_type import LeaveType
    from .leave_v2 import LeaveV2
    from .leave_v2half_day import LeaveV2HalfDay
    from .leave_webhook import LeaveWebhook
    from .leave_webhook_half_day import LeaveWebhookHalfDay
    from .legal_entity import LegalEntity
    from .location import Location
    from .oauth_scope import OauthScope
    from .policy import Policy
    from .post import Post
    from .post_type import PostType
    from .shift import Shift
    from .shift_location_type import ShiftLocationType
    from .shift_management import ShiftManagement
    from .shift_management_state import ShiftManagementState
    from .supplement import Supplement
    from .task import Task
    from .task_file import TaskFile
    from .taxonomy import Taxonomy
    from .team import Team
    from .webhook import Webhook
    from .webhook_v2 import WebhookV2
    from .workplace import Workplace
_dynamic_imports: typing.Dict[str, str] = {
    "Access": ".access",
    "ApiKey": ".api_key",
    "ApiKeyCreate": ".api_key_create",
    "AtsAnswer": ".ats_answer",
    "AtsAnswerValue": ".ats_answer_value",
    "AtsAnswerValueByteSize": ".ats_answer_value_byte_size",
    "AtsApplication": ".ats_application",
    "AtsApplicationCv": ".ats_application_cv",
    "AtsCandidate": ".ats_candidate",
    "AtsJobPosting": ".ats_job_posting",
    "AtsMessage": ".ats_message",
    "AtsQuestion": ".ats_question",
    "AtsQuestionQuestionType": ".ats_question_question_type",
    "Attendance": ".attendance",
    "AttendanceHalfDay": ".attendance_half_day",
    "AttendanceLocationType": ".attendance_location_type",
    "BreakConfiguration": ".break_configuration",
    "BreakConfigurationsForDate": ".break_configurations_for_date",
    "Code": ".code",
    "Company": ".company",
    "CompanyHoliday": ".company_holiday",
    "CompanyHolidayHalfDay": ".company_holiday_half_day",
    "Compensation": ".compensation",
    "CompensationCalculation": ".compensation_calculation",
    "CompensationCompensationType": ".compensation_compensation_type",
    "CompensationRecurrence": ".compensation_recurrence",
    "CompensationUnit": ".compensation_unit",
    "ContractVersion": ".contract_version",
    "CustomField": ".custom_field",
    "CustomFieldChoiceOptions": ".custom_field_choice_options",
    "CustomFieldV2": ".custom_field_v2",
    "CustomFieldV2ChoiceOptions": ".custom_field_v2choice_options",
    "CustomHeader": ".custom_header",
    "CustomResource": ".custom_resource",
    "CustomResourceValue": ".custom_resource_value",
    "CustomValue": ".custom_value",
    "CustomValueV2": ".custom_value_v2",
    "Document": ".document",
    "Employee": ".employee",
    "EmployeeGender": ".employee_gender",
    "EmployeeHiring": ".employee_hiring",
    "EmployeeHiringBaseCompensationType": ".employee_hiring_base_compensation_type",
    "EmployeeRole": ".employee_role",
    "EmployeeV2": ".employee_v2",
    "EmployeeV2Gender": ".employee_v2gender",
    "EmployeeWebhook": ".employee_webhook",
    "Event": ".event",
    "Expense": ".expense",
    "ExpenseStatus": ".expense_status",
    "FamilySituation": ".family_situation",
    "FamilySituationCivilStatus": ".family_situation_civil_status",
    "Folder": ".folder",
    "Forbidden": ".forbidden",
    "HiringVersion": ".hiring_version",
    "InstallationSettings": ".installation_settings",
    "InstallationSettingsDataItem": ".installation_settings_data_item",
    "InstallationSettingsDataItemAdditionalCompensationTypesItem": ".installation_settings_data_item_additional_compensation_types_item",
    "InstallationSettingsDataItemLeaveTypesItem": ".installation_settings_data_item_leave_types_item",
    "Leave": ".leave",
    "LeaveHalfDay": ".leave_half_day",
    "LeaveType": ".leave_type",
    "LeaveV2": ".leave_v2",
    "LeaveV2HalfDay": ".leave_v2half_day",
    "LeaveWebhook": ".leave_webhook",
    "LeaveWebhookHalfDay": ".leave_webhook_half_day",
    "LegalEntity": ".legal_entity",
    "Location": ".location",
    "OauthScope": ".oauth_scope",
    "Policy": ".policy",
    "Post": ".post",
    "PostType": ".post_type",
    "Shift": ".shift",
    "ShiftLocationType": ".shift_location_type",
    "ShiftManagement": ".shift_management",
    "ShiftManagementState": ".shift_management_state",
    "Supplement": ".supplement",
    "Task": ".task",
    "TaskFile": ".task_file",
    "Taxonomy": ".taxonomy",
    "Team": ".team",
    "Webhook": ".webhook",
    "WebhookV2": ".webhook_v2",
    "Workplace": ".workplace",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Access",
    "ApiKey",
    "ApiKeyCreate",
    "AtsAnswer",
    "AtsAnswerValue",
    "AtsAnswerValueByteSize",
    "AtsApplication",
    "AtsApplicationCv",
    "AtsCandidate",
    "AtsJobPosting",
    "AtsMessage",
    "AtsQuestion",
    "AtsQuestionQuestionType",
    "Attendance",
    "AttendanceHalfDay",
    "AttendanceLocationType",
    "BreakConfiguration",
    "BreakConfigurationsForDate",
    "Code",
    "Company",
    "CompanyHoliday",
    "CompanyHolidayHalfDay",
    "Compensation",
    "CompensationCalculation",
    "CompensationCompensationType",
    "CompensationRecurrence",
    "CompensationUnit",
    "ContractVersion",
    "CustomField",
    "CustomFieldChoiceOptions",
    "CustomFieldV2",
    "CustomFieldV2ChoiceOptions",
    "CustomHeader",
    "CustomResource",
    "CustomResourceValue",
    "CustomValue",
    "CustomValueV2",
    "Document",
    "Employee",
    "EmployeeGender",
    "EmployeeHiring",
    "EmployeeHiringBaseCompensationType",
    "EmployeeRole",
    "EmployeeV2",
    "EmployeeV2Gender",
    "EmployeeWebhook",
    "Event",
    "Expense",
    "ExpenseStatus",
    "FamilySituation",
    "FamilySituationCivilStatus",
    "Folder",
    "Forbidden",
    "HiringVersion",
    "InstallationSettings",
    "InstallationSettingsDataItem",
    "InstallationSettingsDataItemAdditionalCompensationTypesItem",
    "InstallationSettingsDataItemLeaveTypesItem",
    "Leave",
    "LeaveHalfDay",
    "LeaveType",
    "LeaveV2",
    "LeaveV2HalfDay",
    "LeaveWebhook",
    "LeaveWebhookHalfDay",
    "LegalEntity",
    "Location",
    "OauthScope",
    "Policy",
    "Post",
    "PostType",
    "Shift",
    "ShiftLocationType",
    "ShiftManagement",
    "ShiftManagementState",
    "Supplement",
    "Task",
    "TaskFile",
    "Taxonomy",
    "Team",
    "Webhook",
    "WebhookV2",
    "Workplace",
]
