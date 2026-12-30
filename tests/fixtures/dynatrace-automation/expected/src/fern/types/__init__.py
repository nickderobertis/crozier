



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .action_execution import ActionExecution
    from .action_execution_state import ActionExecutionState
    from .business_calendar import BusinessCalendar
    from .business_calendar_request import BusinessCalendarRequest
    from .change_history import ChangeHistory
    from .cron_trigger import CronTrigger
    from .davis_event_config import DavisEventConfig
    from .davis_event_name import DavisEventName
    from .davis_event_name_match import DavisEventNameMatch
    from .davis_event_trigger_config import DavisEventTriggerConfig
    from .davis_problem_categories import DavisProblemCategories
    from .davis_problem_config import DavisProblemConfig
    from .davis_problem_trigger_config import DavisProblemTriggerConfig
    from .duplication_request import DuplicationRequest
    from .entity_tags import EntityTags
    from .entity_tags_match import EntityTagsMatch
    from .error import Error
    from .error_envelope import ErrorEnvelope
    from .event_log import EventLog
    from .event_log_state import EventLogState
    from .event_logs import EventLogs
    from .event_query import EventQuery
    from .event_query_trigger_config import EventQueryTriggerConfig
    from .event_trigger import EventTrigger
    from .event_trigger_config import (
        EventTriggerConfig,
        EventTriggerConfig_DavisEvent,
        EventTriggerConfig_DavisProblem,
        EventTriggerConfig_Event,
    )
    from .event_trigger_preview_response import EventTriggerPreviewResponse
    from .event_trigger_preview_response_trigger_configuration import (
        EventTriggerPreviewResponseTriggerConfiguration,
        EventTriggerPreviewResponseTriggerConfiguration_DavisEvent,
        EventTriggerPreviewResponseTriggerConfiguration_DavisProblem,
        EventTriggerPreviewResponseTriggerConfiguration_Event,
    )
    from .event_trigger_request import EventTriggerRequest
    from .event_type import EventType
    from .execution import Execution
    from .execution_request import ExecutionRequest
    from .execution_request_state import ExecutionRequestState
    from .execution_state import ExecutionState
    from .fixed_offset_rule import FixedOffsetRule
    from .fixed_offset_rule_preview_request import FixedOffsetRulePreviewRequest
    from .grouping_rule import GroupingRule
    from .grouping_rule_preview_request import GroupingRulePreviewRequest
    from .holiday import Holiday
    from .holiday_response import HolidayResponse
    from .holidays import Holidays
    from .interval_trigger import IntervalTrigger
    from .maybe_string_array import MaybeStringArray
    from .modification_info import ModificationInfo
    from .paginated_business_calendar_list import PaginatedBusinessCalendarList
    from .paginated_change_history import PaginatedChangeHistory
    from .paginated_execution_list import PaginatedExecutionList
    from .paginated_rule_list import PaginatedRuleList
    from .paginated_workflow_list import PaginatedWorkflowList
    from .preview_task_input_response import PreviewTaskInputResponse
    from .r_rule import RRule
    from .r_rule_byday_item import RRuleBydayItem
    from .r_rule_byworkday import RRuleByworkday
    from .r_rule_freq import RRuleFreq
    from .r_rule_preview_request import RRulePreviewRequest
    from .r_rule_wkst import RRuleWkst
    from .relative_offset_rule import RelativeOffsetRule
    from .relative_offset_rule_direction import RelativeOffsetRuleDirection
    from .relative_offset_rule_preview_request import RelativeOffsetRulePreviewRequest
    from .rule import Rule
    from .rule_preview_request import (
        RulePreviewRequest,
        RulePreviewRequest_FixedOffset,
        RulePreviewRequest_Grouping,
        RulePreviewRequest_RelativeOffset,
        RulePreviewRequest_Rrule,
    )
    from .rule_preview_response import RulePreviewResponse
    from .rule_request import RuleRequest
    from .rule_request_rule_type import RuleRequestRuleType
    from .rule_rule_type import RuleRuleType
    from .schedule import Schedule
    from .schedule_filter_parameters import ScheduleFilterParameters
    from .schedule_input import ScheduleInput
    from .schedule_input_type import ScheduleInputType
    from .schedule_input_value import ScheduleInputValue
    from .schedule_inputs import ScheduleInputs
    from .schedule_preview_response import SchedulePreviewResponse
    from .schedule_request import ScheduleRequest
    from .schedule_request_timezone import ScheduleRequestTimezone
    from .schedule_timezone import ScheduleTimezone
    from .schedule_trigger import ScheduleTrigger, ScheduleTrigger_Cron, ScheduleTrigger_Interval, ScheduleTrigger_Time
    from .source import Source
    from .source_model import SourceModel
    from .task import Task
    from .task_active import TaskActive
    from .task_concurrency import TaskConcurrency
    from .task_condition_option import TaskConditionOption
    from .task_condition_option_else import TaskConditionOptionElse
    from .task_condition_option_states_value import TaskConditionOptionStatesValue
    from .task_execution import TaskExecution
    from .task_execution_position import TaskExecutionPosition
    from .task_execution_state import TaskExecutionState
    from .task_executions import TaskExecutions
    from .task_position import TaskPosition
    from .task_retry_option import TaskRetryOption
    from .task_retry_option_count import TaskRetryOptionCount
    from .task_retry_option_delay import TaskRetryOptionDelay
    from .task_timeout import TaskTimeout
    from .task_transition import TaskTransition
    from .task_transitions import TaskTransitions
    from .tasks import Tasks
    from .throttle import Throttle
    from .throttle_limit_event import ThrottleLimitEvent
    from .throttle_limit_events import ThrottleLimitEvents
    from .throttle_request import ThrottleRequest
    from .time_trigger import TimeTrigger
    from .trigger import Trigger
    from .trigger_request import TriggerRequest
    from .user_settings import UserSettings
    from .version_response import VersionResponse
    from .weekdays import Weekdays
    from .weekdays_item import WeekdaysItem
    from .workflow import Workflow
    from .workflow_owner_type import WorkflowOwnerType
    from .workflow_request import WorkflowRequest
    from .workflow_request_owner_type import WorkflowRequestOwnerType
_dynamic_imports: typing.Dict[str, str] = {
    "ActionExecution": ".action_execution",
    "ActionExecutionState": ".action_execution_state",
    "BusinessCalendar": ".business_calendar",
    "BusinessCalendarRequest": ".business_calendar_request",
    "ChangeHistory": ".change_history",
    "CronTrigger": ".cron_trigger",
    "DavisEventConfig": ".davis_event_config",
    "DavisEventName": ".davis_event_name",
    "DavisEventNameMatch": ".davis_event_name_match",
    "DavisEventTriggerConfig": ".davis_event_trigger_config",
    "DavisProblemCategories": ".davis_problem_categories",
    "DavisProblemConfig": ".davis_problem_config",
    "DavisProblemTriggerConfig": ".davis_problem_trigger_config",
    "DuplicationRequest": ".duplication_request",
    "EntityTags": ".entity_tags",
    "EntityTagsMatch": ".entity_tags_match",
    "Error": ".error",
    "ErrorEnvelope": ".error_envelope",
    "EventLog": ".event_log",
    "EventLogState": ".event_log_state",
    "EventLogs": ".event_logs",
    "EventQuery": ".event_query",
    "EventQueryTriggerConfig": ".event_query_trigger_config",
    "EventTrigger": ".event_trigger",
    "EventTriggerConfig": ".event_trigger_config",
    "EventTriggerConfig_DavisEvent": ".event_trigger_config",
    "EventTriggerConfig_DavisProblem": ".event_trigger_config",
    "EventTriggerConfig_Event": ".event_trigger_config",
    "EventTriggerPreviewResponse": ".event_trigger_preview_response",
    "EventTriggerPreviewResponseTriggerConfiguration": ".event_trigger_preview_response_trigger_configuration",
    "EventTriggerPreviewResponseTriggerConfiguration_DavisEvent": ".event_trigger_preview_response_trigger_configuration",
    "EventTriggerPreviewResponseTriggerConfiguration_DavisProblem": ".event_trigger_preview_response_trigger_configuration",
    "EventTriggerPreviewResponseTriggerConfiguration_Event": ".event_trigger_preview_response_trigger_configuration",
    "EventTriggerRequest": ".event_trigger_request",
    "EventType": ".event_type",
    "Execution": ".execution",
    "ExecutionRequest": ".execution_request",
    "ExecutionRequestState": ".execution_request_state",
    "ExecutionState": ".execution_state",
    "FixedOffsetRule": ".fixed_offset_rule",
    "FixedOffsetRulePreviewRequest": ".fixed_offset_rule_preview_request",
    "GroupingRule": ".grouping_rule",
    "GroupingRulePreviewRequest": ".grouping_rule_preview_request",
    "Holiday": ".holiday",
    "HolidayResponse": ".holiday_response",
    "Holidays": ".holidays",
    "IntervalTrigger": ".interval_trigger",
    "MaybeStringArray": ".maybe_string_array",
    "ModificationInfo": ".modification_info",
    "PaginatedBusinessCalendarList": ".paginated_business_calendar_list",
    "PaginatedChangeHistory": ".paginated_change_history",
    "PaginatedExecutionList": ".paginated_execution_list",
    "PaginatedRuleList": ".paginated_rule_list",
    "PaginatedWorkflowList": ".paginated_workflow_list",
    "PreviewTaskInputResponse": ".preview_task_input_response",
    "RRule": ".r_rule",
    "RRuleBydayItem": ".r_rule_byday_item",
    "RRuleByworkday": ".r_rule_byworkday",
    "RRuleFreq": ".r_rule_freq",
    "RRulePreviewRequest": ".r_rule_preview_request",
    "RRuleWkst": ".r_rule_wkst",
    "RelativeOffsetRule": ".relative_offset_rule",
    "RelativeOffsetRuleDirection": ".relative_offset_rule_direction",
    "RelativeOffsetRulePreviewRequest": ".relative_offset_rule_preview_request",
    "Rule": ".rule",
    "RulePreviewRequest": ".rule_preview_request",
    "RulePreviewRequest_FixedOffset": ".rule_preview_request",
    "RulePreviewRequest_Grouping": ".rule_preview_request",
    "RulePreviewRequest_RelativeOffset": ".rule_preview_request",
    "RulePreviewRequest_Rrule": ".rule_preview_request",
    "RulePreviewResponse": ".rule_preview_response",
    "RuleRequest": ".rule_request",
    "RuleRequestRuleType": ".rule_request_rule_type",
    "RuleRuleType": ".rule_rule_type",
    "Schedule": ".schedule",
    "ScheduleFilterParameters": ".schedule_filter_parameters",
    "ScheduleInput": ".schedule_input",
    "ScheduleInputType": ".schedule_input_type",
    "ScheduleInputValue": ".schedule_input_value",
    "ScheduleInputs": ".schedule_inputs",
    "SchedulePreviewResponse": ".schedule_preview_response",
    "ScheduleRequest": ".schedule_request",
    "ScheduleRequestTimezone": ".schedule_request_timezone",
    "ScheduleTimezone": ".schedule_timezone",
    "ScheduleTrigger": ".schedule_trigger",
    "ScheduleTrigger_Cron": ".schedule_trigger",
    "ScheduleTrigger_Interval": ".schedule_trigger",
    "ScheduleTrigger_Time": ".schedule_trigger",
    "Source": ".source",
    "SourceModel": ".source_model",
    "Task": ".task",
    "TaskActive": ".task_active",
    "TaskConcurrency": ".task_concurrency",
    "TaskConditionOption": ".task_condition_option",
    "TaskConditionOptionElse": ".task_condition_option_else",
    "TaskConditionOptionStatesValue": ".task_condition_option_states_value",
    "TaskExecution": ".task_execution",
    "TaskExecutionPosition": ".task_execution_position",
    "TaskExecutionState": ".task_execution_state",
    "TaskExecutions": ".task_executions",
    "TaskPosition": ".task_position",
    "TaskRetryOption": ".task_retry_option",
    "TaskRetryOptionCount": ".task_retry_option_count",
    "TaskRetryOptionDelay": ".task_retry_option_delay",
    "TaskTimeout": ".task_timeout",
    "TaskTransition": ".task_transition",
    "TaskTransitions": ".task_transitions",
    "Tasks": ".tasks",
    "Throttle": ".throttle",
    "ThrottleLimitEvent": ".throttle_limit_event",
    "ThrottleLimitEvents": ".throttle_limit_events",
    "ThrottleRequest": ".throttle_request",
    "TimeTrigger": ".time_trigger",
    "Trigger": ".trigger",
    "TriggerRequest": ".trigger_request",
    "UserSettings": ".user_settings",
    "VersionResponse": ".version_response",
    "Weekdays": ".weekdays",
    "WeekdaysItem": ".weekdays_item",
    "Workflow": ".workflow",
    "WorkflowOwnerType": ".workflow_owner_type",
    "WorkflowRequest": ".workflow_request",
    "WorkflowRequestOwnerType": ".workflow_request_owner_type",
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
    "ActionExecution",
    "ActionExecutionState",
    "BusinessCalendar",
    "BusinessCalendarRequest",
    "ChangeHistory",
    "CronTrigger",
    "DavisEventConfig",
    "DavisEventName",
    "DavisEventNameMatch",
    "DavisEventTriggerConfig",
    "DavisProblemCategories",
    "DavisProblemConfig",
    "DavisProblemTriggerConfig",
    "DuplicationRequest",
    "EntityTags",
    "EntityTagsMatch",
    "Error",
    "ErrorEnvelope",
    "EventLog",
    "EventLogState",
    "EventLogs",
    "EventQuery",
    "EventQueryTriggerConfig",
    "EventTrigger",
    "EventTriggerConfig",
    "EventTriggerConfig_DavisEvent",
    "EventTriggerConfig_DavisProblem",
    "EventTriggerConfig_Event",
    "EventTriggerPreviewResponse",
    "EventTriggerPreviewResponseTriggerConfiguration",
    "EventTriggerPreviewResponseTriggerConfiguration_DavisEvent",
    "EventTriggerPreviewResponseTriggerConfiguration_DavisProblem",
    "EventTriggerPreviewResponseTriggerConfiguration_Event",
    "EventTriggerRequest",
    "EventType",
    "Execution",
    "ExecutionRequest",
    "ExecutionRequestState",
    "ExecutionState",
    "FixedOffsetRule",
    "FixedOffsetRulePreviewRequest",
    "GroupingRule",
    "GroupingRulePreviewRequest",
    "Holiday",
    "HolidayResponse",
    "Holidays",
    "IntervalTrigger",
    "MaybeStringArray",
    "ModificationInfo",
    "PaginatedBusinessCalendarList",
    "PaginatedChangeHistory",
    "PaginatedExecutionList",
    "PaginatedRuleList",
    "PaginatedWorkflowList",
    "PreviewTaskInputResponse",
    "RRule",
    "RRuleBydayItem",
    "RRuleByworkday",
    "RRuleFreq",
    "RRulePreviewRequest",
    "RRuleWkst",
    "RelativeOffsetRule",
    "RelativeOffsetRuleDirection",
    "RelativeOffsetRulePreviewRequest",
    "Rule",
    "RulePreviewRequest",
    "RulePreviewRequest_FixedOffset",
    "RulePreviewRequest_Grouping",
    "RulePreviewRequest_RelativeOffset",
    "RulePreviewRequest_Rrule",
    "RulePreviewResponse",
    "RuleRequest",
    "RuleRequestRuleType",
    "RuleRuleType",
    "Schedule",
    "ScheduleFilterParameters",
    "ScheduleInput",
    "ScheduleInputType",
    "ScheduleInputValue",
    "ScheduleInputs",
    "SchedulePreviewResponse",
    "ScheduleRequest",
    "ScheduleRequestTimezone",
    "ScheduleTimezone",
    "ScheduleTrigger",
    "ScheduleTrigger_Cron",
    "ScheduleTrigger_Interval",
    "ScheduleTrigger_Time",
    "Source",
    "SourceModel",
    "Task",
    "TaskActive",
    "TaskConcurrency",
    "TaskConditionOption",
    "TaskConditionOptionElse",
    "TaskConditionOptionStatesValue",
    "TaskExecution",
    "TaskExecutionPosition",
    "TaskExecutionState",
    "TaskExecutions",
    "TaskPosition",
    "TaskRetryOption",
    "TaskRetryOptionCount",
    "TaskRetryOptionDelay",
    "TaskTimeout",
    "TaskTransition",
    "TaskTransitions",
    "Tasks",
    "Throttle",
    "ThrottleLimitEvent",
    "ThrottleLimitEvents",
    "ThrottleRequest",
    "TimeTrigger",
    "Trigger",
    "TriggerRequest",
    "UserSettings",
    "VersionResponse",
    "Weekdays",
    "WeekdaysItem",
    "Workflow",
    "WorkflowOwnerType",
    "WorkflowRequest",
    "WorkflowRequestOwnerType",
]
