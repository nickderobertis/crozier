



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        DeleteAgentsSessionsSessionIdResponse,
        GetAgentsArtifactsArtifactIdDownloadRequestFormat,
        GetAgentsArtifactsArtifactIdResponse,
        GetAgentsSessionsRequestStatus,
        GetAgentsSessionsResponse,
        GetAgentsSessionsResponsePagination,
        GetAgentsSessionsSessionIdArtifactsRequestType,
        GetAgentsSessionsSessionIdArtifactsResponse,
        GetAgentsSessionsSessionIdProgressResponse,
        GetAgentsSessionsSessionIdResponse,
        GetAgentsSessionsSessionIdStatusResponse,
        GetAgentsSessionsSessionIdStatusResponseData,
        PostAgentsSessionsResponse,
        PostAgentsSessionsSessionIdAgentsPauseResponse,
        PostAgentsSessionsSessionIdAgentsStartResponse,
        PostAgentsSessionsSessionIdAgentsStartResponseData,
        PostAgentsSessionsSessionIdAgentsStartResponseDataAgentsItem,
        PostAgentsSessionsSessionIdAgentsStopResponse,
        PostAgentsSessionsSessionIdFeedbackResponse,
        PostAgentsSessionsSessionIdFeedbackResponseData,
        PutAgentsSessionsSessionIdResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteAgentsSessionsSessionIdResponse": ".types",
    "GetAgentsArtifactsArtifactIdDownloadRequestFormat": ".types",
    "GetAgentsArtifactsArtifactIdResponse": ".types",
    "GetAgentsSessionsRequestStatus": ".types",
    "GetAgentsSessionsResponse": ".types",
    "GetAgentsSessionsResponsePagination": ".types",
    "GetAgentsSessionsSessionIdArtifactsRequestType": ".types",
    "GetAgentsSessionsSessionIdArtifactsResponse": ".types",
    "GetAgentsSessionsSessionIdProgressResponse": ".types",
    "GetAgentsSessionsSessionIdResponse": ".types",
    "GetAgentsSessionsSessionIdStatusResponse": ".types",
    "GetAgentsSessionsSessionIdStatusResponseData": ".types",
    "PostAgentsSessionsResponse": ".types",
    "PostAgentsSessionsSessionIdAgentsPauseResponse": ".types",
    "PostAgentsSessionsSessionIdAgentsStartResponse": ".types",
    "PostAgentsSessionsSessionIdAgentsStartResponseData": ".types",
    "PostAgentsSessionsSessionIdAgentsStartResponseDataAgentsItem": ".types",
    "PostAgentsSessionsSessionIdAgentsStopResponse": ".types",
    "PostAgentsSessionsSessionIdFeedbackResponse": ".types",
    "PostAgentsSessionsSessionIdFeedbackResponseData": ".types",
    "PutAgentsSessionsSessionIdResponse": ".types",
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
    "DeleteAgentsSessionsSessionIdResponse",
    "GetAgentsArtifactsArtifactIdDownloadRequestFormat",
    "GetAgentsArtifactsArtifactIdResponse",
    "GetAgentsSessionsRequestStatus",
    "GetAgentsSessionsResponse",
    "GetAgentsSessionsResponsePagination",
    "GetAgentsSessionsSessionIdArtifactsRequestType",
    "GetAgentsSessionsSessionIdArtifactsResponse",
    "GetAgentsSessionsSessionIdProgressResponse",
    "GetAgentsSessionsSessionIdResponse",
    "GetAgentsSessionsSessionIdStatusResponse",
    "GetAgentsSessionsSessionIdStatusResponseData",
    "PostAgentsSessionsResponse",
    "PostAgentsSessionsSessionIdAgentsPauseResponse",
    "PostAgentsSessionsSessionIdAgentsStartResponse",
    "PostAgentsSessionsSessionIdAgentsStartResponseData",
    "PostAgentsSessionsSessionIdAgentsStartResponseDataAgentsItem",
    "PostAgentsSessionsSessionIdAgentsStopResponse",
    "PostAgentsSessionsSessionIdFeedbackResponse",
    "PostAgentsSessionsSessionIdFeedbackResponseData",
    "PutAgentsSessionsSessionIdResponse",
]
