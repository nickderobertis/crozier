



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .attached_context import AttachedContext
    from .automation_out import AutomationOut
    from .automation_out_email_format import AutomationOutEmailFormat
    from .automation_out_kind import AutomationOutKind
    from .bank_limits_out import BankLimitsOut
    from .bank_out import BankOut
    from .bank_rate_operand import BankRateOperand
    from .bank_rate_operand_side import BankRateOperandSide
    from .capture_payload import CapturePayload
    from .card_installment_quote_out import CardInstallmentQuoteOut
    from .category_out import CategoryOut
    from .chat_message_out import ChatMessageOut
    from .chat_message_out_role import ChatMessageOutRole
    from .chat_session_detail import ChatSessionDetail
    from .chat_session_out import ChatSessionOut
    from .chunk_out import ChunkOut
    from .column_out import ColumnOut
    from .compaction_result import CompactionResult
    from .comparison_out import ComparisonOut
    from .component import Component
    from .components_response import ComponentsResponse
    from .condition_spec import ConditionSpec
    from .condition_spec_left import (
        ConditionSpecLeft,
        ConditionSpecLeft_BankRate,
        ConditionSpecLeft_Finance,
        ConditionSpecLeft_ProfitShare,
    )
    from .condition_spec_operator import ConditionSpecOperator
    from .condition_spec_right import (
        ConditionSpecRight,
        ConditionSpecRight_BankRate,
        ConditionSpecRight_Constant,
        ConditionSpecRight_Finance,
        ConditionSpecRight_ProfitShare,
    )
    from .constant_operand import ConstantOperand
    from .constraints_out import ConstraintsOut
    from .context_level_out import ContextLevelOut
    from .context_location import ContextLocation
    from .conversion_out import ConversionOut
    from .decimals import Decimals
    from .dependency_out import DependencyOut
    from .export_cell_in import ExportCellIn
    from .export_cell_in_value import ExportCellInValue
    from .export_column_in import ExportColumnIn
    from .export_column_in_align import ExportColumnInAlign
    from .export_request_format import ExportRequestFormat
    from .export_request_source import ExportRequestSource, ExportRequestSource_Report, ExportRequestSource_Table
    from .export_row_in import ExportRowIn
    from .export_table_in import ExportTableIn
    from .family_out import FamilyOut
    from .finance_operand import FinanceOperand
    from .finance_operand_metric import FinanceOperandMetric
    from .finance_quote_out import FinanceQuoteOut
    from .health_out import HealthOut
    from .http_validation_error import HttpValidationError
    from .intersection_out import IntersectionOut
    from .live_overview_state import LiveOverviewState
    from .live_overview_state_status import LiveOverviewStateStatus
    from .message_feedback_out import MessageFeedbackOut
    from .message_feedback_out_rating import MessageFeedbackOutRating
    from .mile_rate_out import MileRateOut
    from .model_out import ModelOut
    from .models_response import ModelsResponse
    from .notification_settings_out import NotificationSettingsOut
    from .page_context import PageContext
    from .payment_row_out import PaymentRowOut
    from .prepared_attachment_out import PreparedAttachmentOut
    from .prepared_attachment_out_kind import PreparedAttachmentOutKind
    from .prepared_attachment_ref import PreparedAttachmentRef
    from .product_out import ProductOut
    from .profile_out import ProfileOut
    from .profit_share_operand import ProfitShareOperand
    from .profit_share_operand_metric import ProfitShareOperandMetric
    from .profit_share_operand_term_unit import ProfitShareOperandTermUnit
    from .profit_share_quote_out import ProfitShareQuoteOut
    from .ranked_bank_out import RankedBankOut
    from .rate_out import RateOut
    from .ready_out import ReadyOut
    from .recommendation_out import RecommendationOut
    from .report_out import ReportOut
    from .report_source import ReportSource
    from .report_summary import ReportSummary
    from .reset_password_response import ResetPasswordResponse
    from .row_out import RowOut
    from .row_out_cells_value import RowOutCellsValue
    from .saved_view_out import SavedViewOut
    from .search_response import SearchResponse
    from .stats_out import StatsOut
    from .stream_event import StreamEvent
    from .stream_event_automation_action import StreamEventAutomationAction
    from .stream_event_mode import StreamEventMode
    from .stream_event_tool_name import StreamEventToolName
    from .stream_event_type import StreamEventType
    from .table_detail_out import TableDetailOut
    from .table_list_out import TableListOut
    from .table_metadata_column import TableMetadataColumn
    from .table_metadata_context_message import TableMetadataContextMessage
    from .table_metadata_context_message_role import TableMetadataContextMessageRole
    from .table_metadata_out import TableMetadataOut
    from .table_metadata_row import TableMetadataRow
    from .table_metadata_row_cells_value import TableMetadataRowCellsValue
    from .table_metadata_snapshot import TableMetadataSnapshot
    from .table_overview_out import TableOverviewOut
    from .table_overview_started import TableOverviewStarted
    from .table_overview_started_status import TableOverviewStartedStatus
    from .table_overview_state import TableOverviewState
    from .table_overview_state_status import TableOverviewStateStatus
    from .table_source import TableSource
    from .table_summary_out import TableSummaryOut
    from .token_pair import TokenPair
    from .tool_result import ToolResult
    from .tool_result_name import ToolResultName
    from .unavailable_out import UnavailableOut
    from .unread_count import UnreadCount
    from .user_out import UserOut
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .voice_response_out import VoiceResponseOut
    from .voice_transcription_out import VoiceTranscriptionOut
_dynamic_imports: typing.Dict[str, str] = {
    "AttachedContext": ".attached_context",
    "AutomationOut": ".automation_out",
    "AutomationOutEmailFormat": ".automation_out_email_format",
    "AutomationOutKind": ".automation_out_kind",
    "BankLimitsOut": ".bank_limits_out",
    "BankOut": ".bank_out",
    "BankRateOperand": ".bank_rate_operand",
    "BankRateOperandSide": ".bank_rate_operand_side",
    "CapturePayload": ".capture_payload",
    "CardInstallmentQuoteOut": ".card_installment_quote_out",
    "CategoryOut": ".category_out",
    "ChatMessageOut": ".chat_message_out",
    "ChatMessageOutRole": ".chat_message_out_role",
    "ChatSessionDetail": ".chat_session_detail",
    "ChatSessionOut": ".chat_session_out",
    "ChunkOut": ".chunk_out",
    "ColumnOut": ".column_out",
    "CompactionResult": ".compaction_result",
    "ComparisonOut": ".comparison_out",
    "Component": ".component",
    "ComponentsResponse": ".components_response",
    "ConditionSpec": ".condition_spec",
    "ConditionSpecLeft": ".condition_spec_left",
    "ConditionSpecLeft_BankRate": ".condition_spec_left",
    "ConditionSpecLeft_Finance": ".condition_spec_left",
    "ConditionSpecLeft_ProfitShare": ".condition_spec_left",
    "ConditionSpecOperator": ".condition_spec_operator",
    "ConditionSpecRight": ".condition_spec_right",
    "ConditionSpecRight_BankRate": ".condition_spec_right",
    "ConditionSpecRight_Constant": ".condition_spec_right",
    "ConditionSpecRight_Finance": ".condition_spec_right",
    "ConditionSpecRight_ProfitShare": ".condition_spec_right",
    "ConstantOperand": ".constant_operand",
    "ConstraintsOut": ".constraints_out",
    "ContextLevelOut": ".context_level_out",
    "ContextLocation": ".context_location",
    "ConversionOut": ".conversion_out",
    "Decimals": ".decimals",
    "DependencyOut": ".dependency_out",
    "ExportCellIn": ".export_cell_in",
    "ExportCellInValue": ".export_cell_in_value",
    "ExportColumnIn": ".export_column_in",
    "ExportColumnInAlign": ".export_column_in_align",
    "ExportRequestFormat": ".export_request_format",
    "ExportRequestSource": ".export_request_source",
    "ExportRequestSource_Report": ".export_request_source",
    "ExportRequestSource_Table": ".export_request_source",
    "ExportRowIn": ".export_row_in",
    "ExportTableIn": ".export_table_in",
    "FamilyOut": ".family_out",
    "FinanceOperand": ".finance_operand",
    "FinanceOperandMetric": ".finance_operand_metric",
    "FinanceQuoteOut": ".finance_quote_out",
    "HealthOut": ".health_out",
    "HttpValidationError": ".http_validation_error",
    "IntersectionOut": ".intersection_out",
    "LiveOverviewState": ".live_overview_state",
    "LiveOverviewStateStatus": ".live_overview_state_status",
    "MessageFeedbackOut": ".message_feedback_out",
    "MessageFeedbackOutRating": ".message_feedback_out_rating",
    "MileRateOut": ".mile_rate_out",
    "ModelOut": ".model_out",
    "ModelsResponse": ".models_response",
    "NotificationSettingsOut": ".notification_settings_out",
    "PageContext": ".page_context",
    "PaymentRowOut": ".payment_row_out",
    "PreparedAttachmentOut": ".prepared_attachment_out",
    "PreparedAttachmentOutKind": ".prepared_attachment_out_kind",
    "PreparedAttachmentRef": ".prepared_attachment_ref",
    "ProductOut": ".product_out",
    "ProfileOut": ".profile_out",
    "ProfitShareOperand": ".profit_share_operand",
    "ProfitShareOperandMetric": ".profit_share_operand_metric",
    "ProfitShareOperandTermUnit": ".profit_share_operand_term_unit",
    "ProfitShareQuoteOut": ".profit_share_quote_out",
    "RankedBankOut": ".ranked_bank_out",
    "RateOut": ".rate_out",
    "ReadyOut": ".ready_out",
    "RecommendationOut": ".recommendation_out",
    "ReportOut": ".report_out",
    "ReportSource": ".report_source",
    "ReportSummary": ".report_summary",
    "ResetPasswordResponse": ".reset_password_response",
    "RowOut": ".row_out",
    "RowOutCellsValue": ".row_out_cells_value",
    "SavedViewOut": ".saved_view_out",
    "SearchResponse": ".search_response",
    "StatsOut": ".stats_out",
    "StreamEvent": ".stream_event",
    "StreamEventAutomationAction": ".stream_event_automation_action",
    "StreamEventMode": ".stream_event_mode",
    "StreamEventToolName": ".stream_event_tool_name",
    "StreamEventType": ".stream_event_type",
    "TableDetailOut": ".table_detail_out",
    "TableListOut": ".table_list_out",
    "TableMetadataColumn": ".table_metadata_column",
    "TableMetadataContextMessage": ".table_metadata_context_message",
    "TableMetadataContextMessageRole": ".table_metadata_context_message_role",
    "TableMetadataOut": ".table_metadata_out",
    "TableMetadataRow": ".table_metadata_row",
    "TableMetadataRowCellsValue": ".table_metadata_row_cells_value",
    "TableMetadataSnapshot": ".table_metadata_snapshot",
    "TableOverviewOut": ".table_overview_out",
    "TableOverviewStarted": ".table_overview_started",
    "TableOverviewStartedStatus": ".table_overview_started_status",
    "TableOverviewState": ".table_overview_state",
    "TableOverviewStateStatus": ".table_overview_state_status",
    "TableSource": ".table_source",
    "TableSummaryOut": ".table_summary_out",
    "TokenPair": ".token_pair",
    "ToolResult": ".tool_result",
    "ToolResultName": ".tool_result_name",
    "UnavailableOut": ".unavailable_out",
    "UnreadCount": ".unread_count",
    "UserOut": ".user_out",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VoiceResponseOut": ".voice_response_out",
    "VoiceTranscriptionOut": ".voice_transcription_out",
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
    "AttachedContext",
    "AutomationOut",
    "AutomationOutEmailFormat",
    "AutomationOutKind",
    "BankLimitsOut",
    "BankOut",
    "BankRateOperand",
    "BankRateOperandSide",
    "CapturePayload",
    "CardInstallmentQuoteOut",
    "CategoryOut",
    "ChatMessageOut",
    "ChatMessageOutRole",
    "ChatSessionDetail",
    "ChatSessionOut",
    "ChunkOut",
    "ColumnOut",
    "CompactionResult",
    "ComparisonOut",
    "Component",
    "ComponentsResponse",
    "ConditionSpec",
    "ConditionSpecLeft",
    "ConditionSpecLeft_BankRate",
    "ConditionSpecLeft_Finance",
    "ConditionSpecLeft_ProfitShare",
    "ConditionSpecOperator",
    "ConditionSpecRight",
    "ConditionSpecRight_BankRate",
    "ConditionSpecRight_Constant",
    "ConditionSpecRight_Finance",
    "ConditionSpecRight_ProfitShare",
    "ConstantOperand",
    "ConstraintsOut",
    "ContextLevelOut",
    "ContextLocation",
    "ConversionOut",
    "Decimals",
    "DependencyOut",
    "ExportCellIn",
    "ExportCellInValue",
    "ExportColumnIn",
    "ExportColumnInAlign",
    "ExportRequestFormat",
    "ExportRequestSource",
    "ExportRequestSource_Report",
    "ExportRequestSource_Table",
    "ExportRowIn",
    "ExportTableIn",
    "FamilyOut",
    "FinanceOperand",
    "FinanceOperandMetric",
    "FinanceQuoteOut",
    "HealthOut",
    "HttpValidationError",
    "IntersectionOut",
    "LiveOverviewState",
    "LiveOverviewStateStatus",
    "MessageFeedbackOut",
    "MessageFeedbackOutRating",
    "MileRateOut",
    "ModelOut",
    "ModelsResponse",
    "NotificationSettingsOut",
    "PageContext",
    "PaymentRowOut",
    "PreparedAttachmentOut",
    "PreparedAttachmentOutKind",
    "PreparedAttachmentRef",
    "ProductOut",
    "ProfileOut",
    "ProfitShareOperand",
    "ProfitShareOperandMetric",
    "ProfitShareOperandTermUnit",
    "ProfitShareQuoteOut",
    "RankedBankOut",
    "RateOut",
    "ReadyOut",
    "RecommendationOut",
    "ReportOut",
    "ReportSource",
    "ReportSummary",
    "ResetPasswordResponse",
    "RowOut",
    "RowOutCellsValue",
    "SavedViewOut",
    "SearchResponse",
    "StatsOut",
    "StreamEvent",
    "StreamEventAutomationAction",
    "StreamEventMode",
    "StreamEventToolName",
    "StreamEventType",
    "TableDetailOut",
    "TableListOut",
    "TableMetadataColumn",
    "TableMetadataContextMessage",
    "TableMetadataContextMessageRole",
    "TableMetadataOut",
    "TableMetadataRow",
    "TableMetadataRowCellsValue",
    "TableMetadataSnapshot",
    "TableOverviewOut",
    "TableOverviewStarted",
    "TableOverviewStartedStatus",
    "TableOverviewState",
    "TableOverviewStateStatus",
    "TableSource",
    "TableSummaryOut",
    "TokenPair",
    "ToolResult",
    "ToolResultName",
    "UnavailableOut",
    "UnreadCount",
    "UserOut",
    "ValidationError",
    "ValidationErrorLocItem",
    "VoiceResponseOut",
    "VoiceTranscriptionOut",
]
