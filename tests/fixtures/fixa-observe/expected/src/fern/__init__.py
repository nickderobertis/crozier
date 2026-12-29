



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AlertWithDetails,
        AlertWithDetailsDetails,
        AlertWithDetailsType,
        Call,
        CallError,
        CallResult,
        CallStatus,
        CallWithIncludes,
        CallWithIncludesResult,
        CallWithIncludesStatus,
        DeleteEvaluationsGroupsIdResponse,
        ErrorResponse,
        EvalResultType,
        EvalSetAlertDetails,
        Evaluation,
        EvaluationGroup,
        EvaluationGroupInput,
        EvaluationInput,
        EvaluationResult,
        EvaluationTemplate,
        EvaluationTemplateInput,
        EvaluationWithIncludes,
        GeneralEvaluation,
        GeneralEvaluationWithIncludes,
        Interruption,
        LatencyAlertDetails,
        LatencyAlertDetailsCooldownPeriod,
        LatencyAlertDetailsLookbackPeriod,
        LatencyAlertDetailsPercentile,
        LatencyBlock,
        Message,
        Role,
        SavedSearchEvaluationInput,
        SavedSearchWithIncludes,
        Scenario,
        ScenarioEvaluationInput,
        ScenarioInput,
        ScenarioWithIncludes,
        Test,
        TestAgent,
    )
    from .errors import BadRequestError, InternalServerError, NotFoundError
    from . import alerts, calls, searches
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .alerts import (
        CreateAlertDetails,
        CreateAlertResponse,
        CreateAlertType,
        DeleteAlertResponse,
        ListAlertsResponse,
        UpdateAlertResponse,
    )
    from .calls import GetCallResponse, UploadCallRequestLanguage, UploadCallResponse
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .searches import (
        CreateSearchResponse,
        DeleteSearchResponse,
        GetDefaultSearchResponse,
        GetSearchResponse,
        ListSearchesResponse,
        UpdateSearchResponse,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AlertWithDetails": ".types",
    "AlertWithDetailsDetails": ".types",
    "AlertWithDetailsType": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "Call": ".types",
    "CallError": ".types",
    "CallResult": ".types",
    "CallStatus": ".types",
    "CallWithIncludes": ".types",
    "CallWithIncludesResult": ".types",
    "CallWithIncludesStatus": ".types",
    "CreateAlertDetails": ".alerts",
    "CreateAlertResponse": ".alerts",
    "CreateAlertType": ".alerts",
    "CreateSearchResponse": ".searches",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeleteAlertResponse": ".alerts",
    "DeleteEvaluationsGroupsIdResponse": ".types",
    "DeleteSearchResponse": ".searches",
    "ErrorResponse": ".types",
    "EvalResultType": ".types",
    "EvalSetAlertDetails": ".types",
    "Evaluation": ".types",
    "EvaluationGroup": ".types",
    "EvaluationGroupInput": ".types",
    "EvaluationInput": ".types",
    "EvaluationResult": ".types",
    "EvaluationTemplate": ".types",
    "EvaluationTemplateInput": ".types",
    "EvaluationWithIncludes": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GeneralEvaluation": ".types",
    "GeneralEvaluationWithIncludes": ".types",
    "GetCallResponse": ".calls",
    "GetDefaultSearchResponse": ".searches",
    "GetSearchResponse": ".searches",
    "InternalServerError": ".errors",
    "Interruption": ".types",
    "LatencyAlertDetails": ".types",
    "LatencyAlertDetailsCooldownPeriod": ".types",
    "LatencyAlertDetailsLookbackPeriod": ".types",
    "LatencyAlertDetailsPercentile": ".types",
    "LatencyBlock": ".types",
    "ListAlertsResponse": ".alerts",
    "ListSearchesResponse": ".searches",
    "Message": ".types",
    "NotFoundError": ".errors",
    "Role": ".types",
    "SavedSearchEvaluationInput": ".types",
    "SavedSearchWithIncludes": ".types",
    "Scenario": ".types",
    "ScenarioEvaluationInput": ".types",
    "ScenarioInput": ".types",
    "ScenarioWithIncludes": ".types",
    "Test": ".types",
    "TestAgent": ".types",
    "UpdateAlertResponse": ".alerts",
    "UpdateSearchResponse": ".searches",
    "UploadCallRequestLanguage": ".calls",
    "UploadCallResponse": ".calls",
    "__version__": ".version",
    "alerts": ".alerts",
    "calls": ".calls",
    "searches": ".searches",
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
    "AsyncFernApi",
    "BadRequestError",
    "Call",
    "CallError",
    "CallResult",
    "CallStatus",
    "CallWithIncludes",
    "CallWithIncludesResult",
    "CallWithIncludesStatus",
    "CreateAlertDetails",
    "CreateAlertResponse",
    "CreateAlertType",
    "CreateSearchResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeleteAlertResponse",
    "DeleteEvaluationsGroupsIdResponse",
    "DeleteSearchResponse",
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
    "FernApi",
    "FernApiEnvironment",
    "GeneralEvaluation",
    "GeneralEvaluationWithIncludes",
    "GetCallResponse",
    "GetDefaultSearchResponse",
    "GetSearchResponse",
    "InternalServerError",
    "Interruption",
    "LatencyAlertDetails",
    "LatencyAlertDetailsCooldownPeriod",
    "LatencyAlertDetailsLookbackPeriod",
    "LatencyAlertDetailsPercentile",
    "LatencyBlock",
    "ListAlertsResponse",
    "ListSearchesResponse",
    "Message",
    "NotFoundError",
    "Role",
    "SavedSearchEvaluationInput",
    "SavedSearchWithIncludes",
    "Scenario",
    "ScenarioEvaluationInput",
    "ScenarioInput",
    "ScenarioWithIncludes",
    "Test",
    "TestAgent",
    "UpdateAlertResponse",
    "UpdateSearchResponse",
    "UploadCallRequestLanguage",
    "UploadCallResponse",
    "__version__",
    "alerts",
    "calls",
    "searches",
]
