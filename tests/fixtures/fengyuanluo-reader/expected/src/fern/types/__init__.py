



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .book import Book
    from .book_list_response import BookListResponse
    from .book_source import BookSource
    from .book_source_list_response import BookSourceListResponse
    from .book_source_order import BookSourceOrder
    from .book_source_rule_review import BookSourceRuleReview
    from .book_source_summary import BookSourceSummary
    from .chapter import Chapter
    from .chapter_content_response import ChapterContentResponse
    from .chapter_list_response import ChapterListResponse
    from .check_event import CheckEvent
    from .check_event_type import CheckEventType
    from .check_failure_code import CheckFailureCode
    from .check_options import CheckOptions
    from .check_stage_flow import CheckStageFlow
    from .check_stage_name import CheckStageName
    from .check_stage_result import CheckStageResult
    from .check_task import CheckTask
    from .check_task_item import CheckTaskItem
    from .check_task_item_status import CheckTaskItemStatus
    from .debug_event import DebugEvent
    from .debug_event_level import DebugEventLevel
    from .debug_event_type import DebugEventType
    from .debug_mode import DebugMode
    from .debug_session import DebugSession
    from .debug_session_status import DebugSessionStatus
    from .enabled_update import EnabledUpdate
    from .error import Error
    from .health_response import HealthResponse
    from .health_response_status import HealthResponseStatus
    from .import_book_source_item_result import ImportBookSourceItemResult
    from .import_book_source_item_result_status import ImportBookSourceItemResultStatus
    from .import_book_sources_result import ImportBookSourcesResult
    from .import_options import ImportOptions
    from .import_options_group_mode import ImportOptionsGroupMode
    from .import_options_update_policy import ImportOptionsUpdatePolicy
    from .import_remote_error import ImportRemoteError
    from .page_meta import PageMeta
    from .replace_rule import ReplaceRule
    from .replace_rule_list_response import ReplaceRuleListResponse
    from .replace_rule_test_response import ReplaceRuleTestResponse
    from .rule_object import RuleObject
    from .search_book import SearchBook
    from .search_response import SearchResponse
    from .source_urls_document import SourceUrlsDocument
    from .source_warning import SourceWarning
    from .task_status import TaskStatus
    from .trace import Trace
    from .version_response import VersionResponse
_dynamic_imports: typing.Dict[str, str] = {
    "Book": ".book",
    "BookListResponse": ".book_list_response",
    "BookSource": ".book_source",
    "BookSourceListResponse": ".book_source_list_response",
    "BookSourceOrder": ".book_source_order",
    "BookSourceRuleReview": ".book_source_rule_review",
    "BookSourceSummary": ".book_source_summary",
    "Chapter": ".chapter",
    "ChapterContentResponse": ".chapter_content_response",
    "ChapterListResponse": ".chapter_list_response",
    "CheckEvent": ".check_event",
    "CheckEventType": ".check_event_type",
    "CheckFailureCode": ".check_failure_code",
    "CheckOptions": ".check_options",
    "CheckStageFlow": ".check_stage_flow",
    "CheckStageName": ".check_stage_name",
    "CheckStageResult": ".check_stage_result",
    "CheckTask": ".check_task",
    "CheckTaskItem": ".check_task_item",
    "CheckTaskItemStatus": ".check_task_item_status",
    "DebugEvent": ".debug_event",
    "DebugEventLevel": ".debug_event_level",
    "DebugEventType": ".debug_event_type",
    "DebugMode": ".debug_mode",
    "DebugSession": ".debug_session",
    "DebugSessionStatus": ".debug_session_status",
    "EnabledUpdate": ".enabled_update",
    "Error": ".error",
    "HealthResponse": ".health_response",
    "HealthResponseStatus": ".health_response_status",
    "ImportBookSourceItemResult": ".import_book_source_item_result",
    "ImportBookSourceItemResultStatus": ".import_book_source_item_result_status",
    "ImportBookSourcesResult": ".import_book_sources_result",
    "ImportOptions": ".import_options",
    "ImportOptionsGroupMode": ".import_options_group_mode",
    "ImportOptionsUpdatePolicy": ".import_options_update_policy",
    "ImportRemoteError": ".import_remote_error",
    "PageMeta": ".page_meta",
    "ReplaceRule": ".replace_rule",
    "ReplaceRuleListResponse": ".replace_rule_list_response",
    "ReplaceRuleTestResponse": ".replace_rule_test_response",
    "RuleObject": ".rule_object",
    "SearchBook": ".search_book",
    "SearchResponse": ".search_response",
    "SourceUrlsDocument": ".source_urls_document",
    "SourceWarning": ".source_warning",
    "TaskStatus": ".task_status",
    "Trace": ".trace",
    "VersionResponse": ".version_response",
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
    "Book",
    "BookListResponse",
    "BookSource",
    "BookSourceListResponse",
    "BookSourceOrder",
    "BookSourceRuleReview",
    "BookSourceSummary",
    "Chapter",
    "ChapterContentResponse",
    "ChapterListResponse",
    "CheckEvent",
    "CheckEventType",
    "CheckFailureCode",
    "CheckOptions",
    "CheckStageFlow",
    "CheckStageName",
    "CheckStageResult",
    "CheckTask",
    "CheckTaskItem",
    "CheckTaskItemStatus",
    "DebugEvent",
    "DebugEventLevel",
    "DebugEventType",
    "DebugMode",
    "DebugSession",
    "DebugSessionStatus",
    "EnabledUpdate",
    "Error",
    "HealthResponse",
    "HealthResponseStatus",
    "ImportBookSourceItemResult",
    "ImportBookSourceItemResultStatus",
    "ImportBookSourcesResult",
    "ImportOptions",
    "ImportOptionsGroupMode",
    "ImportOptionsUpdatePolicy",
    "ImportRemoteError",
    "PageMeta",
    "ReplaceRule",
    "ReplaceRuleListResponse",
    "ReplaceRuleTestResponse",
    "RuleObject",
    "SearchBook",
    "SearchResponse",
    "SourceUrlsDocument",
    "SourceWarning",
    "TaskStatus",
    "Trace",
    "VersionResponse",
]
