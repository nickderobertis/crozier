



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ActionContext,
        AuthorizationFailed,
        AuthorizationFailedReason,
        AuthorizationFailedReasonEight,
        AuthorizationFailedReasonEighteen,
        AuthorizationFailedReasonEleven,
        AuthorizationFailedReasonFifteen,
        AuthorizationFailedReasonFive,
        AuthorizationFailedReasonFour,
        AuthorizationFailedReasonFourteen,
        AuthorizationFailedReasonNine,
        AuthorizationFailedReasonOne,
        AuthorizationFailedReasonSeven,
        AuthorizationFailedReasonSeventeen,
        AuthorizationFailedReasonSix,
        AuthorizationFailedReasonSixteen,
        AuthorizationFailedReasonTen,
        AuthorizationFailedReasonThirteen,
        AuthorizationFailedReasonThree,
        AuthorizationFailedReasonTwelve,
        AuthorizationFailedReasonTwo,
        AuthorizationFailedReasonZero,
        AuthorizationFailedTag,
        BadRequest,
        BadRequestErrorBody,
        Date,
        HttpApiDecodeError,
        HttpApiDecodeErrorTag,
        Issue,
        IssueTag,
        PropertyKey,
        PropertyKeyTag,
        PropertyKeyTagTag,
        Unauthorized,
        UnauthorizedErrorBody,
    )
    from .errors import BadRequestError, InternalServerError, NotFoundError, ServiceUnavailableError, UnauthorizedError
    from . import monitoring, projects
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .monitoring import (
        MonitoringAuthRequestAction,
        MonitoringAuthRequestPrincipal,
        MonitoringAuthRequestResource,
        MonitoringAuthResponse,
    )
    from .projects import (
        ProjectsFindByIdResponse,
        ProjectsFindProjectHistoryByIdResponse,
        ProjectsFindProjectHistoryByIdResponseChangesItem,
        ProjectsListResponse,
        ProjectsListResponseProjectsItem,
        ProjectsUpdateResponse,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ActionContext": ".types",
    "AsyncFernApi": ".client",
    "AuthorizationFailed": ".types",
    "AuthorizationFailedReason": ".types",
    "AuthorizationFailedReasonEight": ".types",
    "AuthorizationFailedReasonEighteen": ".types",
    "AuthorizationFailedReasonEleven": ".types",
    "AuthorizationFailedReasonFifteen": ".types",
    "AuthorizationFailedReasonFive": ".types",
    "AuthorizationFailedReasonFour": ".types",
    "AuthorizationFailedReasonFourteen": ".types",
    "AuthorizationFailedReasonNine": ".types",
    "AuthorizationFailedReasonOne": ".types",
    "AuthorizationFailedReasonSeven": ".types",
    "AuthorizationFailedReasonSeventeen": ".types",
    "AuthorizationFailedReasonSix": ".types",
    "AuthorizationFailedReasonSixteen": ".types",
    "AuthorizationFailedReasonTen": ".types",
    "AuthorizationFailedReasonThirteen": ".types",
    "AuthorizationFailedReasonThree": ".types",
    "AuthorizationFailedReasonTwelve": ".types",
    "AuthorizationFailedReasonTwo": ".types",
    "AuthorizationFailedReasonZero": ".types",
    "AuthorizationFailedTag": ".types",
    "BadRequest": ".types",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "Date": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "HttpApiDecodeError": ".types",
    "HttpApiDecodeErrorTag": ".types",
    "InternalServerError": ".errors",
    "Issue": ".types",
    "IssueTag": ".types",
    "MonitoringAuthRequestAction": ".monitoring",
    "MonitoringAuthRequestPrincipal": ".monitoring",
    "MonitoringAuthRequestResource": ".monitoring",
    "MonitoringAuthResponse": ".monitoring",
    "NotFoundError": ".errors",
    "ProjectsFindByIdResponse": ".projects",
    "ProjectsFindProjectHistoryByIdResponse": ".projects",
    "ProjectsFindProjectHistoryByIdResponseChangesItem": ".projects",
    "ProjectsListResponse": ".projects",
    "ProjectsListResponseProjectsItem": ".projects",
    "ProjectsUpdateResponse": ".projects",
    "PropertyKey": ".types",
    "PropertyKeyTag": ".types",
    "PropertyKeyTagTag": ".types",
    "ServiceUnavailableError": ".errors",
    "Unauthorized": ".types",
    "UnauthorizedError": ".errors",
    "UnauthorizedErrorBody": ".types",
    "__version__": ".version",
    "monitoring": ".monitoring",
    "projects": ".projects",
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
    "ActionContext",
    "AsyncFernApi",
    "AuthorizationFailed",
    "AuthorizationFailedReason",
    "AuthorizationFailedReasonEight",
    "AuthorizationFailedReasonEighteen",
    "AuthorizationFailedReasonEleven",
    "AuthorizationFailedReasonFifteen",
    "AuthorizationFailedReasonFive",
    "AuthorizationFailedReasonFour",
    "AuthorizationFailedReasonFourteen",
    "AuthorizationFailedReasonNine",
    "AuthorizationFailedReasonOne",
    "AuthorizationFailedReasonSeven",
    "AuthorizationFailedReasonSeventeen",
    "AuthorizationFailedReasonSix",
    "AuthorizationFailedReasonSixteen",
    "AuthorizationFailedReasonTen",
    "AuthorizationFailedReasonThirteen",
    "AuthorizationFailedReasonThree",
    "AuthorizationFailedReasonTwelve",
    "AuthorizationFailedReasonTwo",
    "AuthorizationFailedReasonZero",
    "AuthorizationFailedTag",
    "BadRequest",
    "BadRequestError",
    "BadRequestErrorBody",
    "Date",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "HttpApiDecodeError",
    "HttpApiDecodeErrorTag",
    "InternalServerError",
    "Issue",
    "IssueTag",
    "MonitoringAuthRequestAction",
    "MonitoringAuthRequestPrincipal",
    "MonitoringAuthRequestResource",
    "MonitoringAuthResponse",
    "NotFoundError",
    "ProjectsFindByIdResponse",
    "ProjectsFindProjectHistoryByIdResponse",
    "ProjectsFindProjectHistoryByIdResponseChangesItem",
    "ProjectsListResponse",
    "ProjectsListResponseProjectsItem",
    "ProjectsUpdateResponse",
    "PropertyKey",
    "PropertyKeyTag",
    "PropertyKeyTagTag",
    "ServiceUnavailableError",
    "Unauthorized",
    "UnauthorizedError",
    "UnauthorizedErrorBody",
    "__version__",
    "monitoring",
    "projects",
]
