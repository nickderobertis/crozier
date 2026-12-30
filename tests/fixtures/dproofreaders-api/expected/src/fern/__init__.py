



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        Charsuite,
        CheckinResponse,
        Error,
        ImageSource,
        PageTextState,
        Project,
        ProjectArtifacts,
        ProjectArtifactsItem,
        ProjectCommentFormat,
        ProjectPage,
        ProjectPageDetail,
        ProjectPageIndex,
        ProjectPageRoundDetail,
        ProjectStats,
        ProjectTransition,
        ProjectTransitionEventType,
        ProofPage,
        ProofPageLanguageDirection,
        ReleaseQueueDetail,
        SiteRoundStats,
        SiteStats,
        SpecialDay,
        UserRoundStats,
        Wordlist,
    )
    from .errors import BadRequestError, ForbiddenError, NotFoundError, TooManyRequestsError, UnauthorizedError
    from . import dictionaries, documents, project, queues, stats, storage
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .project import (
        GetProjectsProjectidPickersetsResponseItem,
        GetProjectsProjectidPickersetsResponseItemSubsetsItem,
        GetProjectsProjectidWordlistsTypeRequestType,
        PutProjectsProjectidPagesPagenameReportbadRequestReason,
        PutProjectsProjectidPagesPagenameResponse,
        PutProjectsProjectidValidatetextResponse,
        PutProjectsProjectidWordcheckResponse,
        PutProjectsProjectidWordlistsTypeRequestType,
    )
    from .queues import GetQueuesQueueidProjectsResponseItem, GetQueuesQueueidStatsResponseItem, GetQueuesRequestShow
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "Charsuite": ".types",
    "CheckinResponse": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetProjectsProjectidPickersetsResponseItem": ".project",
    "GetProjectsProjectidPickersetsResponseItemSubsetsItem": ".project",
    "GetProjectsProjectidWordlistsTypeRequestType": ".project",
    "GetQueuesQueueidProjectsResponseItem": ".queues",
    "GetQueuesQueueidStatsResponseItem": ".queues",
    "GetQueuesRequestShow": ".queues",
    "ImageSource": ".types",
    "NotFoundError": ".errors",
    "PageTextState": ".types",
    "Project": ".types",
    "ProjectArtifacts": ".types",
    "ProjectArtifactsItem": ".types",
    "ProjectCommentFormat": ".types",
    "ProjectPage": ".types",
    "ProjectPageDetail": ".types",
    "ProjectPageIndex": ".types",
    "ProjectPageRoundDetail": ".types",
    "ProjectStats": ".types",
    "ProjectTransition": ".types",
    "ProjectTransitionEventType": ".types",
    "ProofPage": ".types",
    "ProofPageLanguageDirection": ".types",
    "PutProjectsProjectidPagesPagenameReportbadRequestReason": ".project",
    "PutProjectsProjectidPagesPagenameResponse": ".project",
    "PutProjectsProjectidValidatetextResponse": ".project",
    "PutProjectsProjectidWordcheckResponse": ".project",
    "PutProjectsProjectidWordlistsTypeRequestType": ".project",
    "ReleaseQueueDetail": ".types",
    "SiteRoundStats": ".types",
    "SiteStats": ".types",
    "SpecialDay": ".types",
    "TooManyRequestsError": ".errors",
    "UnauthorizedError": ".errors",
    "UserRoundStats": ".types",
    "Wordlist": ".types",
    "__version__": ".version",
    "dictionaries": ".dictionaries",
    "documents": ".documents",
    "project": ".project",
    "queues": ".queues",
    "stats": ".stats",
    "storage": ".storage",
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
    "AsyncFernApi",
    "BadRequestError",
    "Charsuite",
    "CheckinResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetProjectsProjectidPickersetsResponseItem",
    "GetProjectsProjectidPickersetsResponseItemSubsetsItem",
    "GetProjectsProjectidWordlistsTypeRequestType",
    "GetQueuesQueueidProjectsResponseItem",
    "GetQueuesQueueidStatsResponseItem",
    "GetQueuesRequestShow",
    "ImageSource",
    "NotFoundError",
    "PageTextState",
    "Project",
    "ProjectArtifacts",
    "ProjectArtifactsItem",
    "ProjectCommentFormat",
    "ProjectPage",
    "ProjectPageDetail",
    "ProjectPageIndex",
    "ProjectPageRoundDetail",
    "ProjectStats",
    "ProjectTransition",
    "ProjectTransitionEventType",
    "ProofPage",
    "ProofPageLanguageDirection",
    "PutProjectsProjectidPagesPagenameReportbadRequestReason",
    "PutProjectsProjectidPagesPagenameResponse",
    "PutProjectsProjectidValidatetextResponse",
    "PutProjectsProjectidWordcheckResponse",
    "PutProjectsProjectidWordlistsTypeRequestType",
    "ReleaseQueueDetail",
    "SiteRoundStats",
    "SiteStats",
    "SpecialDay",
    "TooManyRequestsError",
    "UnauthorizedError",
    "UserRoundStats",
    "Wordlist",
    "__version__",
    "dictionaries",
    "documents",
    "project",
    "queues",
    "stats",
    "storage",
]
