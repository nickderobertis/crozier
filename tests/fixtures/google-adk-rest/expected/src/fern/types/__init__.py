



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .agent_info import AgentInfo
    from .api_auth import ApiAuth
    from .api_auth_api_key_config import ApiAuthApiKeyConfig
    from .api_key_config import ApiKeyConfig
    from .api_spec import ApiSpec
    from .app_info import AppInfo
    from .app_info_language import AppInfoLanguage
    from .artifact_version import ArtifactVersion
    from .auth_config import AuthConfig
    from .auth_config_google_service_account_config import AuthConfigGoogleServiceAccountConfig
    from .auth_config_http_basic_auth_config import AuthConfigHttpBasicAuthConfig
    from .auth_config_oauth_config import AuthConfigOauthConfig
    from .auth_config_oidc_config import AuthConfigOidcConfig
    from .auth_type import AuthType
    from .behavior import Behavior
    from .blob import Blob
    from .cache_metadata import CacheMetadata
    from .citation import Citation
    from .citation_metadata import CitationMetadata
    from .code_execution_result import CodeExecutionResult
    from .computer_use import ComputerUse
    from .content import Content
    from .create_session_request import CreateSessionRequest
    from .dynamic_retrieval_config import DynamicRetrievalConfig
    from .dynamic_retrieval_config_mode import DynamicRetrievalConfigMode
    from .enterprise_web_search import EnterpriseWebSearch
    from .environment import Environment
    from .event_actions_input import EventActionsInput
    from .event_actions_input_route import EventActionsInputRoute
    from .event_actions_input_route_three_item import EventActionsInputRouteThreeItem
    from .event_actions_output import EventActionsOutput
    from .event_actions_output_route import EventActionsOutputRoute
    from .event_actions_output_route_three_item import EventActionsOutputRouteThreeItem
    from .event_compaction import EventCompaction
    from .event_input import EventInput
    from .event_output import EventOutput
    from .executable_code import ExecutableCode
    from .external_api import ExternalApi
    from .external_api_elastic_search_params import ExternalApiElasticSearchParams
    from .external_api_simple_search_params import ExternalApiSimpleSearchParams
    from .file_data import FileData
    from .file_search import FileSearch
    from .finish_reason import FinishReason
    from .function_call import FunctionCall
    from .function_declaration import FunctionDeclaration
    from .function_response import FunctionResponse
    from .function_response_blob import FunctionResponseBlob
    from .function_response_file_data import FunctionResponseFileData
    from .function_response_part import FunctionResponsePart
    from .function_response_scheduling import FunctionResponseScheduling
    from .generate_content_response_usage_metadata import GenerateContentResponseUsageMetadata
    from .google_maps import GoogleMaps
    from .google_maps_grounding_types import GoogleMapsGroundingTypes
    from .google_maps_places import GoogleMapsPlaces
    from .google_maps_routing import GoogleMapsRouting
    from .google_search import GoogleSearch
    from .google_search_retrieval import GoogleSearchRetrieval
    from .google_type_date import GoogleTypeDate
    from .grounding_chunk import GroundingChunk
    from .grounding_chunk_custom_metadata import GroundingChunkCustomMetadata
    from .grounding_chunk_image import GroundingChunkImage
    from .grounding_chunk_maps import GroundingChunkMaps
    from .grounding_chunk_maps_place_answer_sources import GroundingChunkMapsPlaceAnswerSources
    from .grounding_chunk_maps_place_answer_sources_author_attribution import (
        GroundingChunkMapsPlaceAnswerSourcesAuthorAttribution,
    )
    from .grounding_chunk_maps_place_answer_sources_review_snippet import (
        GroundingChunkMapsPlaceAnswerSourcesReviewSnippet,
    )
    from .grounding_chunk_maps_route import GroundingChunkMapsRoute
    from .grounding_chunk_retrieved_context import GroundingChunkRetrievedContext
    from .grounding_chunk_string_list import GroundingChunkStringList
    from .grounding_chunk_web import GroundingChunkWeb
    from .grounding_metadata import GroundingMetadata
    from .grounding_metadata_source_flagging_uri import GroundingMetadataSourceFlaggingUri
    from .grounding_support import GroundingSupport
    from .http_element_location import HttpElementLocation
    from .http_validation_error import HttpValidationError
    from .image_search import ImageSearch
    from .interval import Interval
    from .language import Language
    from .list_apps_list_apps_get_response import ListAppsListAppsGetResponse
    from .list_apps_response import ListAppsResponse
    from .live_server_go_away import LiveServerGoAway
    from .live_server_session_resumption_update import LiveServerSessionResumptionUpdate
    from .logprobs_result import LogprobsResult
    from .logprobs_result_candidate import LogprobsResultCandidate
    from .logprobs_result_top_candidates import LogprobsResultTopCandidates
    from .mcp_server import McpServer
    from .media_modality import MediaModality
    from .modality_token_count import ModalityTokenCount
    from .node_info import NodeInfo
    from .outcome import Outcome
    from .part import Part
    from .part_media_resolution import PartMediaResolution
    from .part_media_resolution_level import PartMediaResolutionLevel
    from .partial_arg import PartialArg
    from .partial_arg_null_value import PartialArgNullValue
    from .phish_block_threshold import PhishBlockThreshold
    from .rag_chunk import RagChunk
    from .rag_chunk_page_span import RagChunkPageSpan
    from .rag_retrieval_config import RagRetrievalConfig
    from .rag_retrieval_config_filter import RagRetrievalConfigFilter
    from .rag_retrieval_config_hybrid_search import RagRetrievalConfigHybridSearch
    from .rag_retrieval_config_ranking import RagRetrievalConfigRanking
    from .rag_retrieval_config_ranking_llm_ranker import RagRetrievalConfigRankingLlmRanker
    from .rag_retrieval_config_ranking_rank_service import RagRetrievalConfigRankingRankService
    from .retrieval import Retrieval
    from .retrieval_metadata import RetrievalMetadata
    from .run_agent_request import RunAgentRequest
    from .safety_policy import SafetyPolicy
    from .schema import Schema
    from .search_entry_point import SearchEntryPoint
    from .search_types import SearchTypes
    from .segment import Segment
    from .session import Session
    from .streamable_http_transport import StreamableHttpTransport
    from .tool import Tool
    from .tool_call import ToolCall
    from .tool_code_execution import ToolCodeExecution
    from .tool_confirmation import ToolConfirmation
    from .tool_exa_ai_search import ToolExaAiSearch
    from .tool_parallel_ai_search import ToolParallelAiSearch
    from .tool_response import ToolResponse
    from .tool_type import ToolType
    from .traffic_type import TrafficType
    from .transcription import Transcription
    from .turn_complete_reason import TurnCompleteReason
    from .type import Type
    from .ui_widget import UiWidget
    from .url_context import UrlContext
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .vertex_ai_search import VertexAiSearch
    from .vertex_ai_search_data_store_spec import VertexAiSearchDataStoreSpec
    from .vertex_rag_store import VertexRagStore
    from .vertex_rag_store_rag_resource import VertexRagStoreRagResource
    from .video_metadata import VideoMetadata
    from .voice_activity import VoiceActivity
    from .voice_activity_type import VoiceActivityType
    from .web_search import WebSearch
    from .word_info import WordInfo
_dynamic_imports: typing.Dict[str, str] = {
    "AgentInfo": ".agent_info",
    "ApiAuth": ".api_auth",
    "ApiAuthApiKeyConfig": ".api_auth_api_key_config",
    "ApiKeyConfig": ".api_key_config",
    "ApiSpec": ".api_spec",
    "AppInfo": ".app_info",
    "AppInfoLanguage": ".app_info_language",
    "ArtifactVersion": ".artifact_version",
    "AuthConfig": ".auth_config",
    "AuthConfigGoogleServiceAccountConfig": ".auth_config_google_service_account_config",
    "AuthConfigHttpBasicAuthConfig": ".auth_config_http_basic_auth_config",
    "AuthConfigOauthConfig": ".auth_config_oauth_config",
    "AuthConfigOidcConfig": ".auth_config_oidc_config",
    "AuthType": ".auth_type",
    "Behavior": ".behavior",
    "Blob": ".blob",
    "CacheMetadata": ".cache_metadata",
    "Citation": ".citation",
    "CitationMetadata": ".citation_metadata",
    "CodeExecutionResult": ".code_execution_result",
    "ComputerUse": ".computer_use",
    "Content": ".content",
    "CreateSessionRequest": ".create_session_request",
    "DynamicRetrievalConfig": ".dynamic_retrieval_config",
    "DynamicRetrievalConfigMode": ".dynamic_retrieval_config_mode",
    "EnterpriseWebSearch": ".enterprise_web_search",
    "Environment": ".environment",
    "EventActionsInput": ".event_actions_input",
    "EventActionsInputRoute": ".event_actions_input_route",
    "EventActionsInputRouteThreeItem": ".event_actions_input_route_three_item",
    "EventActionsOutput": ".event_actions_output",
    "EventActionsOutputRoute": ".event_actions_output_route",
    "EventActionsOutputRouteThreeItem": ".event_actions_output_route_three_item",
    "EventCompaction": ".event_compaction",
    "EventInput": ".event_input",
    "EventOutput": ".event_output",
    "ExecutableCode": ".executable_code",
    "ExternalApi": ".external_api",
    "ExternalApiElasticSearchParams": ".external_api_elastic_search_params",
    "ExternalApiSimpleSearchParams": ".external_api_simple_search_params",
    "FileData": ".file_data",
    "FileSearch": ".file_search",
    "FinishReason": ".finish_reason",
    "FunctionCall": ".function_call",
    "FunctionDeclaration": ".function_declaration",
    "FunctionResponse": ".function_response",
    "FunctionResponseBlob": ".function_response_blob",
    "FunctionResponseFileData": ".function_response_file_data",
    "FunctionResponsePart": ".function_response_part",
    "FunctionResponseScheduling": ".function_response_scheduling",
    "GenerateContentResponseUsageMetadata": ".generate_content_response_usage_metadata",
    "GoogleMaps": ".google_maps",
    "GoogleMapsGroundingTypes": ".google_maps_grounding_types",
    "GoogleMapsPlaces": ".google_maps_places",
    "GoogleMapsRouting": ".google_maps_routing",
    "GoogleSearch": ".google_search",
    "GoogleSearchRetrieval": ".google_search_retrieval",
    "GoogleTypeDate": ".google_type_date",
    "GroundingChunk": ".grounding_chunk",
    "GroundingChunkCustomMetadata": ".grounding_chunk_custom_metadata",
    "GroundingChunkImage": ".grounding_chunk_image",
    "GroundingChunkMaps": ".grounding_chunk_maps",
    "GroundingChunkMapsPlaceAnswerSources": ".grounding_chunk_maps_place_answer_sources",
    "GroundingChunkMapsPlaceAnswerSourcesAuthorAttribution": ".grounding_chunk_maps_place_answer_sources_author_attribution",
    "GroundingChunkMapsPlaceAnswerSourcesReviewSnippet": ".grounding_chunk_maps_place_answer_sources_review_snippet",
    "GroundingChunkMapsRoute": ".grounding_chunk_maps_route",
    "GroundingChunkRetrievedContext": ".grounding_chunk_retrieved_context",
    "GroundingChunkStringList": ".grounding_chunk_string_list",
    "GroundingChunkWeb": ".grounding_chunk_web",
    "GroundingMetadata": ".grounding_metadata",
    "GroundingMetadataSourceFlaggingUri": ".grounding_metadata_source_flagging_uri",
    "GroundingSupport": ".grounding_support",
    "HttpElementLocation": ".http_element_location",
    "HttpValidationError": ".http_validation_error",
    "ImageSearch": ".image_search",
    "Interval": ".interval",
    "Language": ".language",
    "ListAppsListAppsGetResponse": ".list_apps_list_apps_get_response",
    "ListAppsResponse": ".list_apps_response",
    "LiveServerGoAway": ".live_server_go_away",
    "LiveServerSessionResumptionUpdate": ".live_server_session_resumption_update",
    "LogprobsResult": ".logprobs_result",
    "LogprobsResultCandidate": ".logprobs_result_candidate",
    "LogprobsResultTopCandidates": ".logprobs_result_top_candidates",
    "McpServer": ".mcp_server",
    "MediaModality": ".media_modality",
    "ModalityTokenCount": ".modality_token_count",
    "NodeInfo": ".node_info",
    "Outcome": ".outcome",
    "Part": ".part",
    "PartMediaResolution": ".part_media_resolution",
    "PartMediaResolutionLevel": ".part_media_resolution_level",
    "PartialArg": ".partial_arg",
    "PartialArgNullValue": ".partial_arg_null_value",
    "PhishBlockThreshold": ".phish_block_threshold",
    "RagChunk": ".rag_chunk",
    "RagChunkPageSpan": ".rag_chunk_page_span",
    "RagRetrievalConfig": ".rag_retrieval_config",
    "RagRetrievalConfigFilter": ".rag_retrieval_config_filter",
    "RagRetrievalConfigHybridSearch": ".rag_retrieval_config_hybrid_search",
    "RagRetrievalConfigRanking": ".rag_retrieval_config_ranking",
    "RagRetrievalConfigRankingLlmRanker": ".rag_retrieval_config_ranking_llm_ranker",
    "RagRetrievalConfigRankingRankService": ".rag_retrieval_config_ranking_rank_service",
    "Retrieval": ".retrieval",
    "RetrievalMetadata": ".retrieval_metadata",
    "RunAgentRequest": ".run_agent_request",
    "SafetyPolicy": ".safety_policy",
    "Schema": ".schema",
    "SearchEntryPoint": ".search_entry_point",
    "SearchTypes": ".search_types",
    "Segment": ".segment",
    "Session": ".session",
    "StreamableHttpTransport": ".streamable_http_transport",
    "Tool": ".tool",
    "ToolCall": ".tool_call",
    "ToolCodeExecution": ".tool_code_execution",
    "ToolConfirmation": ".tool_confirmation",
    "ToolExaAiSearch": ".tool_exa_ai_search",
    "ToolParallelAiSearch": ".tool_parallel_ai_search",
    "ToolResponse": ".tool_response",
    "ToolType": ".tool_type",
    "TrafficType": ".traffic_type",
    "Transcription": ".transcription",
    "TurnCompleteReason": ".turn_complete_reason",
    "Type": ".type",
    "UiWidget": ".ui_widget",
    "UrlContext": ".url_context",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "VertexAiSearch": ".vertex_ai_search",
    "VertexAiSearchDataStoreSpec": ".vertex_ai_search_data_store_spec",
    "VertexRagStore": ".vertex_rag_store",
    "VertexRagStoreRagResource": ".vertex_rag_store_rag_resource",
    "VideoMetadata": ".video_metadata",
    "VoiceActivity": ".voice_activity",
    "VoiceActivityType": ".voice_activity_type",
    "WebSearch": ".web_search",
    "WordInfo": ".word_info",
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
    "AgentInfo",
    "ApiAuth",
    "ApiAuthApiKeyConfig",
    "ApiKeyConfig",
    "ApiSpec",
    "AppInfo",
    "AppInfoLanguage",
    "ArtifactVersion",
    "AuthConfig",
    "AuthConfigGoogleServiceAccountConfig",
    "AuthConfigHttpBasicAuthConfig",
    "AuthConfigOauthConfig",
    "AuthConfigOidcConfig",
    "AuthType",
    "Behavior",
    "Blob",
    "CacheMetadata",
    "Citation",
    "CitationMetadata",
    "CodeExecutionResult",
    "ComputerUse",
    "Content",
    "CreateSessionRequest",
    "DynamicRetrievalConfig",
    "DynamicRetrievalConfigMode",
    "EnterpriseWebSearch",
    "Environment",
    "EventActionsInput",
    "EventActionsInputRoute",
    "EventActionsInputRouteThreeItem",
    "EventActionsOutput",
    "EventActionsOutputRoute",
    "EventActionsOutputRouteThreeItem",
    "EventCompaction",
    "EventInput",
    "EventOutput",
    "ExecutableCode",
    "ExternalApi",
    "ExternalApiElasticSearchParams",
    "ExternalApiSimpleSearchParams",
    "FileData",
    "FileSearch",
    "FinishReason",
    "FunctionCall",
    "FunctionDeclaration",
    "FunctionResponse",
    "FunctionResponseBlob",
    "FunctionResponseFileData",
    "FunctionResponsePart",
    "FunctionResponseScheduling",
    "GenerateContentResponseUsageMetadata",
    "GoogleMaps",
    "GoogleMapsGroundingTypes",
    "GoogleMapsPlaces",
    "GoogleMapsRouting",
    "GoogleSearch",
    "GoogleSearchRetrieval",
    "GoogleTypeDate",
    "GroundingChunk",
    "GroundingChunkCustomMetadata",
    "GroundingChunkImage",
    "GroundingChunkMaps",
    "GroundingChunkMapsPlaceAnswerSources",
    "GroundingChunkMapsPlaceAnswerSourcesAuthorAttribution",
    "GroundingChunkMapsPlaceAnswerSourcesReviewSnippet",
    "GroundingChunkMapsRoute",
    "GroundingChunkRetrievedContext",
    "GroundingChunkStringList",
    "GroundingChunkWeb",
    "GroundingMetadata",
    "GroundingMetadataSourceFlaggingUri",
    "GroundingSupport",
    "HttpElementLocation",
    "HttpValidationError",
    "ImageSearch",
    "Interval",
    "Language",
    "ListAppsListAppsGetResponse",
    "ListAppsResponse",
    "LiveServerGoAway",
    "LiveServerSessionResumptionUpdate",
    "LogprobsResult",
    "LogprobsResultCandidate",
    "LogprobsResultTopCandidates",
    "McpServer",
    "MediaModality",
    "ModalityTokenCount",
    "NodeInfo",
    "Outcome",
    "Part",
    "PartMediaResolution",
    "PartMediaResolutionLevel",
    "PartialArg",
    "PartialArgNullValue",
    "PhishBlockThreshold",
    "RagChunk",
    "RagChunkPageSpan",
    "RagRetrievalConfig",
    "RagRetrievalConfigFilter",
    "RagRetrievalConfigHybridSearch",
    "RagRetrievalConfigRanking",
    "RagRetrievalConfigRankingLlmRanker",
    "RagRetrievalConfigRankingRankService",
    "Retrieval",
    "RetrievalMetadata",
    "RunAgentRequest",
    "SafetyPolicy",
    "Schema",
    "SearchEntryPoint",
    "SearchTypes",
    "Segment",
    "Session",
    "StreamableHttpTransport",
    "Tool",
    "ToolCall",
    "ToolCodeExecution",
    "ToolConfirmation",
    "ToolExaAiSearch",
    "ToolParallelAiSearch",
    "ToolResponse",
    "ToolType",
    "TrafficType",
    "Transcription",
    "TurnCompleteReason",
    "Type",
    "UiWidget",
    "UrlContext",
    "ValidationError",
    "ValidationErrorLocItem",
    "VertexAiSearch",
    "VertexAiSearchDataStoreSpec",
    "VertexRagStore",
    "VertexRagStoreRagResource",
    "VideoMetadata",
    "VoiceActivity",
    "VoiceActivityType",
    "WebSearch",
    "WordInfo",
]
