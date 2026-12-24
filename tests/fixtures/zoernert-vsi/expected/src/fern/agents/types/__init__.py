



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_agents_sessions_session_id_response import DeleteAgentsSessionsSessionIdResponse
    from .get_agents_artifacts_artifact_id_download_request_format import (
        GetAgentsArtifactsArtifactIdDownloadRequestFormat,
    )
    from .get_agents_artifacts_artifact_id_response import GetAgentsArtifactsArtifactIdResponse
    from .get_agents_sessions_request_status import GetAgentsSessionsRequestStatus
    from .get_agents_sessions_response import GetAgentsSessionsResponse
    from .get_agents_sessions_response_pagination import GetAgentsSessionsResponsePagination
    from .get_agents_sessions_session_id_artifacts_request_type import GetAgentsSessionsSessionIdArtifactsRequestType
    from .get_agents_sessions_session_id_artifacts_response import GetAgentsSessionsSessionIdArtifactsResponse
    from .get_agents_sessions_session_id_progress_response import GetAgentsSessionsSessionIdProgressResponse
    from .get_agents_sessions_session_id_response import GetAgentsSessionsSessionIdResponse
    from .get_agents_sessions_session_id_status_response import GetAgentsSessionsSessionIdStatusResponse
    from .get_agents_sessions_session_id_status_response_data import GetAgentsSessionsSessionIdStatusResponseData
    from .post_agents_sessions_response import PostAgentsSessionsResponse
    from .post_agents_sessions_session_id_agents_pause_response import PostAgentsSessionsSessionIdAgentsPauseResponse
    from .post_agents_sessions_session_id_agents_start_response import PostAgentsSessionsSessionIdAgentsStartResponse
    from .post_agents_sessions_session_id_agents_start_response_data import (
        PostAgentsSessionsSessionIdAgentsStartResponseData,
    )
    from .post_agents_sessions_session_id_agents_start_response_data_agents_item import (
        PostAgentsSessionsSessionIdAgentsStartResponseDataAgentsItem,
    )
    from .post_agents_sessions_session_id_agents_stop_response import PostAgentsSessionsSessionIdAgentsStopResponse
    from .post_agents_sessions_session_id_feedback_response import PostAgentsSessionsSessionIdFeedbackResponse
    from .post_agents_sessions_session_id_feedback_response_data import PostAgentsSessionsSessionIdFeedbackResponseData
    from .put_agents_sessions_session_id_response import PutAgentsSessionsSessionIdResponse
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteAgentsSessionsSessionIdResponse": ".delete_agents_sessions_session_id_response",
    "GetAgentsArtifactsArtifactIdDownloadRequestFormat": ".get_agents_artifacts_artifact_id_download_request_format",
    "GetAgentsArtifactsArtifactIdResponse": ".get_agents_artifacts_artifact_id_response",
    "GetAgentsSessionsRequestStatus": ".get_agents_sessions_request_status",
    "GetAgentsSessionsResponse": ".get_agents_sessions_response",
    "GetAgentsSessionsResponsePagination": ".get_agents_sessions_response_pagination",
    "GetAgentsSessionsSessionIdArtifactsRequestType": ".get_agents_sessions_session_id_artifacts_request_type",
    "GetAgentsSessionsSessionIdArtifactsResponse": ".get_agents_sessions_session_id_artifacts_response",
    "GetAgentsSessionsSessionIdProgressResponse": ".get_agents_sessions_session_id_progress_response",
    "GetAgentsSessionsSessionIdResponse": ".get_agents_sessions_session_id_response",
    "GetAgentsSessionsSessionIdStatusResponse": ".get_agents_sessions_session_id_status_response",
    "GetAgentsSessionsSessionIdStatusResponseData": ".get_agents_sessions_session_id_status_response_data",
    "PostAgentsSessionsResponse": ".post_agents_sessions_response",
    "PostAgentsSessionsSessionIdAgentsPauseResponse": ".post_agents_sessions_session_id_agents_pause_response",
    "PostAgentsSessionsSessionIdAgentsStartResponse": ".post_agents_sessions_session_id_agents_start_response",
    "PostAgentsSessionsSessionIdAgentsStartResponseData": ".post_agents_sessions_session_id_agents_start_response_data",
    "PostAgentsSessionsSessionIdAgentsStartResponseDataAgentsItem": ".post_agents_sessions_session_id_agents_start_response_data_agents_item",
    "PostAgentsSessionsSessionIdAgentsStopResponse": ".post_agents_sessions_session_id_agents_stop_response",
    "PostAgentsSessionsSessionIdFeedbackResponse": ".post_agents_sessions_session_id_feedback_response",
    "PostAgentsSessionsSessionIdFeedbackResponseData": ".post_agents_sessions_session_id_feedback_response_data",
    "PutAgentsSessionsSessionIdResponse": ".put_agents_sessions_session_id_response",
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
