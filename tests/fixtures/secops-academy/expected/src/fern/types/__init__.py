



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .activity import Activity
    from .activity_create_request import ActivityCreateRequest
    from .activity_create_request_correct_answer import ActivityCreateRequestCorrectAnswer
    from .activity_create_request_type import ActivityCreateRequestType
    from .activity_create_request_validation_strategy import ActivityCreateRequestValidationStrategy
    from .activity_type import ActivityType
    from .activity_validation_strategy import ActivityValidationStrategy
    from .attempt_summary import AttemptSummary
    from .auth_response import AuthResponse
    from .badge import Badge
    from .badges_response import BadgesResponse
    from .error_response import ErrorResponse
    from .error_response_details_item import ErrorResponseDetailsItem
    from .history_response import HistoryResponse
    from .history_response_history_item import HistoryResponseHistoryItem
    from .lab_detail import LabDetail
    from .lab_detail_difficulty import LabDetailDifficulty
    from .lab_list_response import LabListResponse
    from .lab_summary import LabSummary
    from .lab_summary_difficulty import LabSummaryDifficulty
    from .metrics_response import MetricsResponse
    from .metrics_response_top_labs_item import MetricsResponseTopLabsItem
    from .submit_response import SubmitResponse
    from .submit_response_simulation_result import SubmitResponseSimulationResult
    from .user_progress import UserProgress
    from .user_progress_labs_progress_item import UserProgressLabsProgressItem
    from .user_summary import UserSummary
    from .user_summary_role import UserSummaryRole
    from .vulnerability import Vulnerability
    from .vulnerability_severity import VulnerabilitySeverity
_dynamic_imports: typing.Dict[str, str] = {
    "Activity": ".activity",
    "ActivityCreateRequest": ".activity_create_request",
    "ActivityCreateRequestCorrectAnswer": ".activity_create_request_correct_answer",
    "ActivityCreateRequestType": ".activity_create_request_type",
    "ActivityCreateRequestValidationStrategy": ".activity_create_request_validation_strategy",
    "ActivityType": ".activity_type",
    "ActivityValidationStrategy": ".activity_validation_strategy",
    "AttemptSummary": ".attempt_summary",
    "AuthResponse": ".auth_response",
    "Badge": ".badge",
    "BadgesResponse": ".badges_response",
    "ErrorResponse": ".error_response",
    "ErrorResponseDetailsItem": ".error_response_details_item",
    "HistoryResponse": ".history_response",
    "HistoryResponseHistoryItem": ".history_response_history_item",
    "LabDetail": ".lab_detail",
    "LabDetailDifficulty": ".lab_detail_difficulty",
    "LabListResponse": ".lab_list_response",
    "LabSummary": ".lab_summary",
    "LabSummaryDifficulty": ".lab_summary_difficulty",
    "MetricsResponse": ".metrics_response",
    "MetricsResponseTopLabsItem": ".metrics_response_top_labs_item",
    "SubmitResponse": ".submit_response",
    "SubmitResponseSimulationResult": ".submit_response_simulation_result",
    "UserProgress": ".user_progress",
    "UserProgressLabsProgressItem": ".user_progress_labs_progress_item",
    "UserSummary": ".user_summary",
    "UserSummaryRole": ".user_summary_role",
    "Vulnerability": ".vulnerability",
    "VulnerabilitySeverity": ".vulnerability_severity",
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
    "Activity",
    "ActivityCreateRequest",
    "ActivityCreateRequestCorrectAnswer",
    "ActivityCreateRequestType",
    "ActivityCreateRequestValidationStrategy",
    "ActivityType",
    "ActivityValidationStrategy",
    "AttemptSummary",
    "AuthResponse",
    "Badge",
    "BadgesResponse",
    "ErrorResponse",
    "ErrorResponseDetailsItem",
    "HistoryResponse",
    "HistoryResponseHistoryItem",
    "LabDetail",
    "LabDetailDifficulty",
    "LabListResponse",
    "LabSummary",
    "LabSummaryDifficulty",
    "MetricsResponse",
    "MetricsResponseTopLabsItem",
    "SubmitResponse",
    "SubmitResponseSimulationResult",
    "UserProgress",
    "UserProgressLabsProgressItem",
    "UserSummary",
    "UserSummaryRole",
    "Vulnerability",
    "VulnerabilitySeverity",
]
