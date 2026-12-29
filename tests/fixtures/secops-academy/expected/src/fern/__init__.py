



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Activity,
        ActivityCreateRequest,
        ActivityCreateRequestCorrectAnswer,
        ActivityCreateRequestType,
        ActivityCreateRequestValidationStrategy,
        ActivityType,
        ActivityValidationStrategy,
        AttemptSummary,
        AuthResponse,
        Badge,
        BadgesResponse,
        ErrorResponse,
        ErrorResponseDetailsItem,
        HistoryResponse,
        HistoryResponseHistoryItem,
        LabDetail,
        LabDetailDifficulty,
        LabListResponse,
        LabSummary,
        LabSummaryDifficulty,
        MetricsResponse,
        MetricsResponseTopLabsItem,
        SubmitResponse,
        SubmitResponseSimulationResult,
        UserProgress,
        UserProgressLabsProgressItem,
        UserSummary,
        UserSummaryRole,
        Vulnerability,
        VulnerabilitySeverity,
    )
    from .errors import BadRequestError, ConflictError, ForbiddenError, NotFoundError, UnauthorizedError
    from . import admin, auth, labs, progress, resolution
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .admin import LabCreateRequestDifficulty, LabUpdateRequestDifficulty
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .labs import GetLabsRequestDifficulty
    from .resolution import SubmitRequestAnswer
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "Activity": ".types",
    "ActivityCreateRequest": ".types",
    "ActivityCreateRequestCorrectAnswer": ".types",
    "ActivityCreateRequestType": ".types",
    "ActivityCreateRequestValidationStrategy": ".types",
    "ActivityType": ".types",
    "ActivityValidationStrategy": ".types",
    "AsyncFernApi": ".client",
    "AttemptSummary": ".types",
    "AuthResponse": ".types",
    "BadRequestError": ".errors",
    "Badge": ".types",
    "BadgesResponse": ".types",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "ErrorResponse": ".types",
    "ErrorResponseDetailsItem": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetLabsRequestDifficulty": ".labs",
    "HistoryResponse": ".types",
    "HistoryResponseHistoryItem": ".types",
    "LabCreateRequestDifficulty": ".admin",
    "LabDetail": ".types",
    "LabDetailDifficulty": ".types",
    "LabListResponse": ".types",
    "LabSummary": ".types",
    "LabSummaryDifficulty": ".types",
    "LabUpdateRequestDifficulty": ".admin",
    "MetricsResponse": ".types",
    "MetricsResponseTopLabsItem": ".types",
    "NotFoundError": ".errors",
    "SubmitRequestAnswer": ".resolution",
    "SubmitResponse": ".types",
    "SubmitResponseSimulationResult": ".types",
    "UnauthorizedError": ".errors",
    "UserProgress": ".types",
    "UserProgressLabsProgressItem": ".types",
    "UserSummary": ".types",
    "UserSummaryRole": ".types",
    "Vulnerability": ".types",
    "VulnerabilitySeverity": ".types",
    "__version__": ".version",
    "admin": ".admin",
    "auth": ".auth",
    "labs": ".labs",
    "progress": ".progress",
    "resolution": ".resolution",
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
    "AsyncFernApi",
    "AttemptSummary",
    "AuthResponse",
    "BadRequestError",
    "Badge",
    "BadgesResponse",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "ErrorResponse",
    "ErrorResponseDetailsItem",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetLabsRequestDifficulty",
    "HistoryResponse",
    "HistoryResponseHistoryItem",
    "LabCreateRequestDifficulty",
    "LabDetail",
    "LabDetailDifficulty",
    "LabListResponse",
    "LabSummary",
    "LabSummaryDifficulty",
    "LabUpdateRequestDifficulty",
    "MetricsResponse",
    "MetricsResponseTopLabsItem",
    "NotFoundError",
    "SubmitRequestAnswer",
    "SubmitResponse",
    "SubmitResponseSimulationResult",
    "UnauthorizedError",
    "UserProgress",
    "UserProgressLabsProgressItem",
    "UserSummary",
    "UserSummaryRole",
    "Vulnerability",
    "VulnerabilitySeverity",
    "__version__",
    "admin",
    "auth",
    "labs",
    "progress",
    "resolution",
]
