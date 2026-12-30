



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .alert_with_details import AlertWithDetails
    from .alert_with_details_details import AlertWithDetailsDetails
    from .alert_with_details_type import AlertWithDetailsType
    from .call import Call
    from .call_error import CallError
    from .call_result import CallResult
    from .call_status import CallStatus
    from .call_with_includes import CallWithIncludes
    from .call_with_includes_result import CallWithIncludesResult
    from .call_with_includes_status import CallWithIncludesStatus
    from .delete_evaluations_groups_id_response import DeleteEvaluationsGroupsIdResponse
    from .error_response import ErrorResponse
    from .eval_result_type import EvalResultType
    from .eval_set_alert_details import EvalSetAlertDetails
    from .evaluation import Evaluation
    from .evaluation_group import EvaluationGroup
    from .evaluation_group_input import EvaluationGroupInput
    from .evaluation_input import EvaluationInput
    from .evaluation_result import EvaluationResult
    from .evaluation_template import EvaluationTemplate
    from .evaluation_template_input import EvaluationTemplateInput
    from .evaluation_with_includes import EvaluationWithIncludes
    from .general_evaluation import GeneralEvaluation
    from .general_evaluation_with_includes import GeneralEvaluationWithIncludes
    from .interruption import Interruption
    from .latency_alert_details import LatencyAlertDetails
    from .latency_alert_details_cooldown_period import LatencyAlertDetailsCooldownPeriod
    from .latency_alert_details_lookback_period import LatencyAlertDetailsLookbackPeriod
    from .latency_alert_details_percentile import LatencyAlertDetailsPercentile
    from .latency_block import LatencyBlock
    from .message import Message
    from .role import Role
    from .saved_search_evaluation_input import SavedSearchEvaluationInput
    from .saved_search_with_includes import SavedSearchWithIncludes
    from .scenario import Scenario
    from .scenario_evaluation_input import ScenarioEvaluationInput
    from .scenario_input import ScenarioInput
    from .scenario_with_includes import ScenarioWithIncludes
    from .test import Test
    from .test_agent import TestAgent
_dynamic_imports: typing.Dict[str, str] = {
    "AlertWithDetails": ".alert_with_details",
    "AlertWithDetailsDetails": ".alert_with_details_details",
    "AlertWithDetailsType": ".alert_with_details_type",
    "Call": ".call",
    "CallError": ".call_error",
    "CallResult": ".call_result",
    "CallStatus": ".call_status",
    "CallWithIncludes": ".call_with_includes",
    "CallWithIncludesResult": ".call_with_includes_result",
    "CallWithIncludesStatus": ".call_with_includes_status",
    "DeleteEvaluationsGroupsIdResponse": ".delete_evaluations_groups_id_response",
    "ErrorResponse": ".error_response",
    "EvalResultType": ".eval_result_type",
    "EvalSetAlertDetails": ".eval_set_alert_details",
    "Evaluation": ".evaluation",
    "EvaluationGroup": ".evaluation_group",
    "EvaluationGroupInput": ".evaluation_group_input",
    "EvaluationInput": ".evaluation_input",
    "EvaluationResult": ".evaluation_result",
    "EvaluationTemplate": ".evaluation_template",
    "EvaluationTemplateInput": ".evaluation_template_input",
    "EvaluationWithIncludes": ".evaluation_with_includes",
    "GeneralEvaluation": ".general_evaluation",
    "GeneralEvaluationWithIncludes": ".general_evaluation_with_includes",
    "Interruption": ".interruption",
    "LatencyAlertDetails": ".latency_alert_details",
    "LatencyAlertDetailsCooldownPeriod": ".latency_alert_details_cooldown_period",
    "LatencyAlertDetailsLookbackPeriod": ".latency_alert_details_lookback_period",
    "LatencyAlertDetailsPercentile": ".latency_alert_details_percentile",
    "LatencyBlock": ".latency_block",
    "Message": ".message",
    "Role": ".role",
    "SavedSearchEvaluationInput": ".saved_search_evaluation_input",
    "SavedSearchWithIncludes": ".saved_search_with_includes",
    "Scenario": ".scenario",
    "ScenarioEvaluationInput": ".scenario_evaluation_input",
    "ScenarioInput": ".scenario_input",
    "ScenarioWithIncludes": ".scenario_with_includes",
    "Test": ".test",
    "TestAgent": ".test_agent",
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
    "AlertWithDetails",
    "AlertWithDetailsDetails",
    "AlertWithDetailsType",
    "Call",
    "CallError",
    "CallResult",
    "CallStatus",
    "CallWithIncludes",
    "CallWithIncludesResult",
    "CallWithIncludesStatus",
    "DeleteEvaluationsGroupsIdResponse",
    "ErrorResponse",
    "EvalResultType",
    "EvalSetAlertDetails",
    "Evaluation",
    "EvaluationGroup",
    "EvaluationGroupInput",
    "EvaluationInput",
    "EvaluationResult",
    "EvaluationTemplate",
    "EvaluationTemplateInput",
    "EvaluationWithIncludes",
    "GeneralEvaluation",
    "GeneralEvaluationWithIncludes",
    "Interruption",
    "LatencyAlertDetails",
    "LatencyAlertDetailsCooldownPeriod",
    "LatencyAlertDetailsLookbackPeriod",
    "LatencyAlertDetailsPercentile",
    "LatencyBlock",
    "Message",
    "Role",
    "SavedSearchEvaluationInput",
    "SavedSearchWithIncludes",
    "Scenario",
    "ScenarioEvaluationInput",
    "ScenarioInput",
    "ScenarioWithIncludes",
    "Test",
    "TestAgent",
]
