



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .actualisation import Actualisation
    from .actualisation_response import ActualisationResponse
    from .application_suggestion import ApplicationSuggestion
    from .application_suggestion_application_type import ApplicationSuggestionApplicationType
    from .application_suggestion_type_slug import ApplicationSuggestionTypeSlug
    from .archive_actualisation_request import ArchiveActualisationRequest
    from .asset import Asset
    from .asset_asset_category import AssetAssetCategory
    from .asset_property_type import AssetPropertyType
    from .asset_vehicle_type import AssetVehicleType
    from .assignee_count import AssigneeCount
    from .attachment import Attachment
    from .attachment_document_type import AttachmentDocumentType
    from .attachment_sender_role import AttachmentSenderRole
    from .bad_request_error_body import BadRequestErrorBody
    from .calculation_draft import CalculationDraft
    from .calculation_request import CalculationRequest
    from .calculation_response import CalculationResponse
    from .child import Child
    from .child_residence_extent import ChildResidenceExtent
    from .constraint_violation_problem import ConstraintViolationProblem
    from .contact_channel import ContactChannel
    from .cost import Cost
    from .cost_cost_type import CostCostType
    from .cost_other_sub_type import CostOtherSubType
    from .count_response import CountResponse
    from .create_financial_assistance_request import CreateFinancialAssistanceRequest
    from .create_message import CreateMessage
    from .create_message_direction import CreateMessageDirection
    from .decision import Decision
    from .decision_option import DecisionOption
    from .direction import Direction
    from .document import Document
    from .document_metadata import DocumentMetadata
    from .document_status import DocumentStatus
    from .document_type import DocumentType
    from .eligibility_response import EligibilityResponse
    from .eligibility_response_reason_code import EligibilityResponseReasonCode
    from .errand import Errand
    from .errand_event_count import ErrandEventCount
    from .errand_event_entry import ErrandEventEntry
    from .errand_type_schema import ErrandTypeSchema
    from .field_descriptor import FieldDescriptor
    from .field_descriptor_type import FieldDescriptorType
    from .financial_assistance_data import FinancialAssistanceData
    from .financial_assistance_data_application_type import FinancialAssistanceDataApplicationType
    from .financial_assistance_data_housing_form import FinancialAssistanceDataHousingForm
    from .financial_assistance_data_marital_status import FinancialAssistanceDataMaritalStatus
    from .financial_assistance_data_norm_type_item import FinancialAssistanceDataNormTypeItem
    from .financial_assistance_data_period_choice import FinancialAssistanceDataPeriodChoice
    from .financial_assistance_metadata import FinancialAssistanceMetadata
    from .financial_assistance_view import FinancialAssistanceView
    from .find_errands_response import FindErrandsResponse
    from .form_snapshot import FormSnapshot
    from .form_snapshot_answer import FormSnapshotAnswer
    from .form_snapshot_attestation import FormSnapshotAttestation
    from .form_snapshot_field import FormSnapshotField
    from .form_snapshot_field_input_type import FormSnapshotFieldInputType
    from .form_snapshot_group import FormSnapshotGroup
    from .form_snapshot_notice import FormSnapshotNotice
    from .form_snapshot_notice_level import FormSnapshotNoticeLevel
    from .form_snapshot_option import FormSnapshotOption
    from .form_snapshot_section import FormSnapshotSection
    from .income import Income
    from .income_income_type import IncomeIncomeType
    from .income_recipient import IncomeRecipient
    from .job_application import JobApplication
    from .journal_entry import JournalEntry
    from .journal_entry_metadata import JournalEntryMetadata
    from .journal_entry_status import JournalEntryStatus
    from .journal_entry_type import JournalEntryType
    from .lifecare_calculation import LifecareCalculation
    from .lifecare_calculation_expense import LifecareCalculationExpense
    from .lifecare_calculation_income import LifecareCalculationIncome
    from .lifecare_calculation_person import LifecareCalculationPerson
    from .lifecare_decision import LifecareDecision
    from .lifecare_decision_person import LifecareDecisionPerson
    from .lifecare_document import LifecareDocument
    from .lookup import Lookup
    from .message import Message
    from .message_attachment import MessageAttachment
    from .message_attachment_sender_role import MessageAttachmentSenderRole
    from .message_direction import MessageDirection
    from .monitoring import Monitoring
    from .monitoring_count import MonitoringCount
    from .monitoring_request import MonitoringRequest
    from .monitoring_request_source import MonitoringRequestSource
    from .monitoring_source import MonitoringSource
    from .namespace_config import NamespaceConfig
    from .norm_expense_input import NormExpenseInput
    from .norm_expense_input_bucket import NormExpenseInputBucket
    from .norm_expense_row import NormExpenseRow
    from .norm_expense_row_bucket import NormExpenseRowBucket
    from .norm_expense_row_origin import NormExpenseRowOrigin
    from .norm_income_input import NormIncomeInput
    from .norm_income_row import NormIncomeRow
    from .norm_income_row_origin import NormIncomeRowOrigin
    from .norm_person_input import NormPersonInput
    from .norm_person_input_role import NormPersonInputRole
    from .norm_person_row import NormPersonRow
    from .norm_person_row_origin import NormPersonRowOrigin
    from .norm_person_row_role import NormPersonRowRole
    from .note import Note
    from .note_count import NoteCount
    from .notification import Notification
    from .notification_sub_type import NotificationSubType
    from .notification_type import NotificationType
    from .paging_and_sorting_meta_data import PagingAndSortingMetaData
    from .payment_status_response import PaymentStatusResponse
    from .pending_benefit import PendingBenefit
    from .permit import Permit
    from .permit_status import PermitStatus
    from .person import Person
    from .person_payment_method import PersonPaymentMethod
    from .person_role import PersonRole
    from .planned_activity import PlannedActivity
    from .planning import Planning
    from .planning_person import PlanningPerson
    from .planning_planning_type import PlanningPlanningType
    from .planning_sfi_course import PlanningSfiCourse
    from .planning_sfi_study_path import PlanningSfiStudyPath
    from .planning_sick_leave_level import PlanningSickLeaveLevel
    from .planning_work_extent import PlanningWorkExtent
    from .prefilled_child import PrefilledChild
    from .problem import Problem
    from .referral import Referral
    from .referral_status import ReferralStatus
    from .renewal_prefill import RenewalPrefill
    from .role_definition import RoleDefinition
    from .section_approval import SectionApproval
    from .section_approval_section import SectionApprovalSection
    from .section_approvals import SectionApprovals
    from .stakeholder import Stakeholder
    from .statistics_response import StatisticsResponse
    from .status_count import StatusCount
    from .status_definition import StatusDefinition
    from .status_history_entry import StatusHistoryEntry
    from .throwable_problem import ThrowableProblem
    from .type_option import TypeOption
    from .type_option_group import TypeOptionGroup
    from .unread_count import UnreadCount
    from .violation import Violation
    from .warning import Warning
    from .warning_count import WarningCount
    from .warning_status import WarningStatus
    from .warning_type import WarningType
_dynamic_imports: typing.Dict[str, str] = {
    "Actualisation": ".actualisation",
    "ActualisationResponse": ".actualisation_response",
    "ApplicationSuggestion": ".application_suggestion",
    "ApplicationSuggestionApplicationType": ".application_suggestion_application_type",
    "ApplicationSuggestionTypeSlug": ".application_suggestion_type_slug",
    "ArchiveActualisationRequest": ".archive_actualisation_request",
    "Asset": ".asset",
    "AssetAssetCategory": ".asset_asset_category",
    "AssetPropertyType": ".asset_property_type",
    "AssetVehicleType": ".asset_vehicle_type",
    "AssigneeCount": ".assignee_count",
    "Attachment": ".attachment",
    "AttachmentDocumentType": ".attachment_document_type",
    "AttachmentSenderRole": ".attachment_sender_role",
    "BadRequestErrorBody": ".bad_request_error_body",
    "CalculationDraft": ".calculation_draft",
    "CalculationRequest": ".calculation_request",
    "CalculationResponse": ".calculation_response",
    "Child": ".child",
    "ChildResidenceExtent": ".child_residence_extent",
    "ConstraintViolationProblem": ".constraint_violation_problem",
    "ContactChannel": ".contact_channel",
    "Cost": ".cost",
    "CostCostType": ".cost_cost_type",
    "CostOtherSubType": ".cost_other_sub_type",
    "CountResponse": ".count_response",
    "CreateFinancialAssistanceRequest": ".create_financial_assistance_request",
    "CreateMessage": ".create_message",
    "CreateMessageDirection": ".create_message_direction",
    "Decision": ".decision",
    "DecisionOption": ".decision_option",
    "Direction": ".direction",
    "Document": ".document",
    "DocumentMetadata": ".document_metadata",
    "DocumentStatus": ".document_status",
    "DocumentType": ".document_type",
    "EligibilityResponse": ".eligibility_response",
    "EligibilityResponseReasonCode": ".eligibility_response_reason_code",
    "Errand": ".errand",
    "ErrandEventCount": ".errand_event_count",
    "ErrandEventEntry": ".errand_event_entry",
    "ErrandTypeSchema": ".errand_type_schema",
    "FieldDescriptor": ".field_descriptor",
    "FieldDescriptorType": ".field_descriptor_type",
    "FinancialAssistanceData": ".financial_assistance_data",
    "FinancialAssistanceDataApplicationType": ".financial_assistance_data_application_type",
    "FinancialAssistanceDataHousingForm": ".financial_assistance_data_housing_form",
    "FinancialAssistanceDataMaritalStatus": ".financial_assistance_data_marital_status",
    "FinancialAssistanceDataNormTypeItem": ".financial_assistance_data_norm_type_item",
    "FinancialAssistanceDataPeriodChoice": ".financial_assistance_data_period_choice",
    "FinancialAssistanceMetadata": ".financial_assistance_metadata",
    "FinancialAssistanceView": ".financial_assistance_view",
    "FindErrandsResponse": ".find_errands_response",
    "FormSnapshot": ".form_snapshot",
    "FormSnapshotAnswer": ".form_snapshot_answer",
    "FormSnapshotAttestation": ".form_snapshot_attestation",
    "FormSnapshotField": ".form_snapshot_field",
    "FormSnapshotFieldInputType": ".form_snapshot_field_input_type",
    "FormSnapshotGroup": ".form_snapshot_group",
    "FormSnapshotNotice": ".form_snapshot_notice",
    "FormSnapshotNoticeLevel": ".form_snapshot_notice_level",
    "FormSnapshotOption": ".form_snapshot_option",
    "FormSnapshotSection": ".form_snapshot_section",
    "Income": ".income",
    "IncomeIncomeType": ".income_income_type",
    "IncomeRecipient": ".income_recipient",
    "JobApplication": ".job_application",
    "JournalEntry": ".journal_entry",
    "JournalEntryMetadata": ".journal_entry_metadata",
    "JournalEntryStatus": ".journal_entry_status",
    "JournalEntryType": ".journal_entry_type",
    "LifecareCalculation": ".lifecare_calculation",
    "LifecareCalculationExpense": ".lifecare_calculation_expense",
    "LifecareCalculationIncome": ".lifecare_calculation_income",
    "LifecareCalculationPerson": ".lifecare_calculation_person",
    "LifecareDecision": ".lifecare_decision",
    "LifecareDecisionPerson": ".lifecare_decision_person",
    "LifecareDocument": ".lifecare_document",
    "Lookup": ".lookup",
    "Message": ".message",
    "MessageAttachment": ".message_attachment",
    "MessageAttachmentSenderRole": ".message_attachment_sender_role",
    "MessageDirection": ".message_direction",
    "Monitoring": ".monitoring",
    "MonitoringCount": ".monitoring_count",
    "MonitoringRequest": ".monitoring_request",
    "MonitoringRequestSource": ".monitoring_request_source",
    "MonitoringSource": ".monitoring_source",
    "NamespaceConfig": ".namespace_config",
    "NormExpenseInput": ".norm_expense_input",
    "NormExpenseInputBucket": ".norm_expense_input_bucket",
    "NormExpenseRow": ".norm_expense_row",
    "NormExpenseRowBucket": ".norm_expense_row_bucket",
    "NormExpenseRowOrigin": ".norm_expense_row_origin",
    "NormIncomeInput": ".norm_income_input",
    "NormIncomeRow": ".norm_income_row",
    "NormIncomeRowOrigin": ".norm_income_row_origin",
    "NormPersonInput": ".norm_person_input",
    "NormPersonInputRole": ".norm_person_input_role",
    "NormPersonRow": ".norm_person_row",
    "NormPersonRowOrigin": ".norm_person_row_origin",
    "NormPersonRowRole": ".norm_person_row_role",
    "Note": ".note",
    "NoteCount": ".note_count",
    "Notification": ".notification",
    "NotificationSubType": ".notification_sub_type",
    "NotificationType": ".notification_type",
    "PagingAndSortingMetaData": ".paging_and_sorting_meta_data",
    "PaymentStatusResponse": ".payment_status_response",
    "PendingBenefit": ".pending_benefit",
    "Permit": ".permit",
    "PermitStatus": ".permit_status",
    "Person": ".person",
    "PersonPaymentMethod": ".person_payment_method",
    "PersonRole": ".person_role",
    "PlannedActivity": ".planned_activity",
    "Planning": ".planning",
    "PlanningPerson": ".planning_person",
    "PlanningPlanningType": ".planning_planning_type",
    "PlanningSfiCourse": ".planning_sfi_course",
    "PlanningSfiStudyPath": ".planning_sfi_study_path",
    "PlanningSickLeaveLevel": ".planning_sick_leave_level",
    "PlanningWorkExtent": ".planning_work_extent",
    "PrefilledChild": ".prefilled_child",
    "Problem": ".problem",
    "Referral": ".referral",
    "ReferralStatus": ".referral_status",
    "RenewalPrefill": ".renewal_prefill",
    "RoleDefinition": ".role_definition",
    "SectionApproval": ".section_approval",
    "SectionApprovalSection": ".section_approval_section",
    "SectionApprovals": ".section_approvals",
    "Stakeholder": ".stakeholder",
    "StatisticsResponse": ".statistics_response",
    "StatusCount": ".status_count",
    "StatusDefinition": ".status_definition",
    "StatusHistoryEntry": ".status_history_entry",
    "ThrowableProblem": ".throwable_problem",
    "TypeOption": ".type_option",
    "TypeOptionGroup": ".type_option_group",
    "UnreadCount": ".unread_count",
    "Violation": ".violation",
    "Warning": ".warning",
    "WarningCount": ".warning_count",
    "WarningStatus": ".warning_status",
    "WarningType": ".warning_type",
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
    "Actualisation",
    "ActualisationResponse",
    "ApplicationSuggestion",
    "ApplicationSuggestionApplicationType",
    "ApplicationSuggestionTypeSlug",
    "ArchiveActualisationRequest",
    "Asset",
    "AssetAssetCategory",
    "AssetPropertyType",
    "AssetVehicleType",
    "AssigneeCount",
    "Attachment",
    "AttachmentDocumentType",
    "AttachmentSenderRole",
    "BadRequestErrorBody",
    "CalculationDraft",
    "CalculationRequest",
    "CalculationResponse",
    "Child",
    "ChildResidenceExtent",
    "ConstraintViolationProblem",
    "ContactChannel",
    "Cost",
    "CostCostType",
    "CostOtherSubType",
    "CountResponse",
    "CreateFinancialAssistanceRequest",
    "CreateMessage",
    "CreateMessageDirection",
    "Decision",
    "DecisionOption",
    "Direction",
    "Document",
    "DocumentMetadata",
    "DocumentStatus",
    "DocumentType",
    "EligibilityResponse",
    "EligibilityResponseReasonCode",
    "Errand",
    "ErrandEventCount",
    "ErrandEventEntry",
    "ErrandTypeSchema",
    "FieldDescriptor",
    "FieldDescriptorType",
    "FinancialAssistanceData",
    "FinancialAssistanceDataApplicationType",
    "FinancialAssistanceDataHousingForm",
    "FinancialAssistanceDataMaritalStatus",
    "FinancialAssistanceDataNormTypeItem",
    "FinancialAssistanceDataPeriodChoice",
    "FinancialAssistanceMetadata",
    "FinancialAssistanceView",
    "FindErrandsResponse",
    "FormSnapshot",
    "FormSnapshotAnswer",
    "FormSnapshotAttestation",
    "FormSnapshotField",
    "FormSnapshotFieldInputType",
    "FormSnapshotGroup",
    "FormSnapshotNotice",
    "FormSnapshotNoticeLevel",
    "FormSnapshotOption",
    "FormSnapshotSection",
    "Income",
    "IncomeIncomeType",
    "IncomeRecipient",
    "JobApplication",
    "JournalEntry",
    "JournalEntryMetadata",
    "JournalEntryStatus",
    "JournalEntryType",
    "LifecareCalculation",
    "LifecareCalculationExpense",
    "LifecareCalculationIncome",
    "LifecareCalculationPerson",
    "LifecareDecision",
    "LifecareDecisionPerson",
    "LifecareDocument",
    "Lookup",
    "Message",
    "MessageAttachment",
    "MessageAttachmentSenderRole",
    "MessageDirection",
    "Monitoring",
    "MonitoringCount",
    "MonitoringRequest",
    "MonitoringRequestSource",
    "MonitoringSource",
    "NamespaceConfig",
    "NormExpenseInput",
    "NormExpenseInputBucket",
    "NormExpenseRow",
    "NormExpenseRowBucket",
    "NormExpenseRowOrigin",
    "NormIncomeInput",
    "NormIncomeRow",
    "NormIncomeRowOrigin",
    "NormPersonInput",
    "NormPersonInputRole",
    "NormPersonRow",
    "NormPersonRowOrigin",
    "NormPersonRowRole",
    "Note",
    "NoteCount",
    "Notification",
    "NotificationSubType",
    "NotificationType",
    "PagingAndSortingMetaData",
    "PaymentStatusResponse",
    "PendingBenefit",
    "Permit",
    "PermitStatus",
    "Person",
    "PersonPaymentMethod",
    "PersonRole",
    "PlannedActivity",
    "Planning",
    "PlanningPerson",
    "PlanningPlanningType",
    "PlanningSfiCourse",
    "PlanningSfiStudyPath",
    "PlanningSickLeaveLevel",
    "PlanningWorkExtent",
    "PrefilledChild",
    "Problem",
    "Referral",
    "ReferralStatus",
    "RenewalPrefill",
    "RoleDefinition",
    "SectionApproval",
    "SectionApprovalSection",
    "SectionApprovals",
    "Stakeholder",
    "StatisticsResponse",
    "StatusCount",
    "StatusDefinition",
    "StatusHistoryEntry",
    "ThrowableProblem",
    "TypeOption",
    "TypeOptionGroup",
    "UnreadCount",
    "Violation",
    "Warning",
    "WarningCount",
    "WarningStatus",
    "WarningType",
]
