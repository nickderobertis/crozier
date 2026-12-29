



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .adaptation_suggestion import AdaptationSuggestion
    from .artifact_list_response import ArtifactListResponse
    from .collection_group import CollectionGroup
    from .country_option import CountryOption
    from .custom_metadata import CustomMetadata
    from .ddgs_metadata import DdgsMetadata
    from .generated_artifact_response import GeneratedArtifactResponse
    from .generated_search_queries import GeneratedSearchQueries
    from .generation_options import GenerationOptions
    from .generation_options_difficulty import GenerationOptionsDifficulty
    from .generation_options_quantity import GenerationOptionsQuantity
    from .grade_option import GradeOption
    from .health_response import HealthResponse
    from .health_response_status import HealthResponseStatus
    from .http_validation_error import HttpValidationError
    from .judged_search_response import JudgedSearchResponse
    from .judgment_result import JudgmentResult
    from .judgment_result_confidence import JudgmentResultConfidence
    from .judgment_result_verdict import JudgmentResultVerdict
    from .library_collection_response import LibraryCollectionResponse
    from .metric_result import MetricResult
    from .metric_result_rating import MetricResultRating
    from .open_alex_metadata import OpenAlexMetadata
    from .paginated_response_preset_response import PaginatedResponsePresetResponse
    from .pagination_meta import PaginationMeta
    from .preset_default_response import PresetDefaultResponse
    from .preset_group import PresetGroup
    from .preset_response import PresetResponse
    from .register_response import RegisterResponse
    from .resource_card import ResourceCard
    from .resource_card_metadata import (
        ResourceCardMetadata,
        ResourceCardMetadata_Custom,
        ResourceCardMetadata_Ddgs,
        ResourceCardMetadata_Openalex,
        ResourceCardMetadata_Youtube,
    )
    from .resource_card_source import ResourceCardSource
    from .resource_card_type import ResourceCardType
    from .resource_flag import ResourceFlag
    from .resource_flag_category import ResourceFlagCategory
    from .resource_flag_severity import ResourceFlagSeverity
    from .saved_resource_list_response import SavedResourceListResponse
    from .saved_resource_response import SavedResourceResponse
    from .service_status import ServiceStatus
    from .service_status_status import ServiceStatusStatus
    from .source_error import SourceError
    from .source_error_source import SourceErrorSource
    from .source_weights import SourceWeights
    from .suggested_collection_response import SuggestedCollectionResponse
    from .token_response import TokenResponse
    from .user_response import UserResponse
    from .validation_error import ValidationError
    from .validation_error_loc_item import ValidationErrorLocItem
    from .youtube_metadata import YoutubeMetadata
_dynamic_imports: typing.Dict[str, str] = {
    "AdaptationSuggestion": ".adaptation_suggestion",
    "ArtifactListResponse": ".artifact_list_response",
    "CollectionGroup": ".collection_group",
    "CountryOption": ".country_option",
    "CustomMetadata": ".custom_metadata",
    "DdgsMetadata": ".ddgs_metadata",
    "GeneratedArtifactResponse": ".generated_artifact_response",
    "GeneratedSearchQueries": ".generated_search_queries",
    "GenerationOptions": ".generation_options",
    "GenerationOptionsDifficulty": ".generation_options_difficulty",
    "GenerationOptionsQuantity": ".generation_options_quantity",
    "GradeOption": ".grade_option",
    "HealthResponse": ".health_response",
    "HealthResponseStatus": ".health_response_status",
    "HttpValidationError": ".http_validation_error",
    "JudgedSearchResponse": ".judged_search_response",
    "JudgmentResult": ".judgment_result",
    "JudgmentResultConfidence": ".judgment_result_confidence",
    "JudgmentResultVerdict": ".judgment_result_verdict",
    "LibraryCollectionResponse": ".library_collection_response",
    "MetricResult": ".metric_result",
    "MetricResultRating": ".metric_result_rating",
    "OpenAlexMetadata": ".open_alex_metadata",
    "PaginatedResponsePresetResponse": ".paginated_response_preset_response",
    "PaginationMeta": ".pagination_meta",
    "PresetDefaultResponse": ".preset_default_response",
    "PresetGroup": ".preset_group",
    "PresetResponse": ".preset_response",
    "RegisterResponse": ".register_response",
    "ResourceCard": ".resource_card",
    "ResourceCardMetadata": ".resource_card_metadata",
    "ResourceCardMetadata_Custom": ".resource_card_metadata",
    "ResourceCardMetadata_Ddgs": ".resource_card_metadata",
    "ResourceCardMetadata_Openalex": ".resource_card_metadata",
    "ResourceCardMetadata_Youtube": ".resource_card_metadata",
    "ResourceCardSource": ".resource_card_source",
    "ResourceCardType": ".resource_card_type",
    "ResourceFlag": ".resource_flag",
    "ResourceFlagCategory": ".resource_flag_category",
    "ResourceFlagSeverity": ".resource_flag_severity",
    "SavedResourceListResponse": ".saved_resource_list_response",
    "SavedResourceResponse": ".saved_resource_response",
    "ServiceStatus": ".service_status",
    "ServiceStatusStatus": ".service_status_status",
    "SourceError": ".source_error",
    "SourceErrorSource": ".source_error_source",
    "SourceWeights": ".source_weights",
    "SuggestedCollectionResponse": ".suggested_collection_response",
    "TokenResponse": ".token_response",
    "UserResponse": ".user_response",
    "ValidationError": ".validation_error",
    "ValidationErrorLocItem": ".validation_error_loc_item",
    "YoutubeMetadata": ".youtube_metadata",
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
    "AdaptationSuggestion",
    "ArtifactListResponse",
    "CollectionGroup",
    "CountryOption",
    "CustomMetadata",
    "DdgsMetadata",
    "GeneratedArtifactResponse",
    "GeneratedSearchQueries",
    "GenerationOptions",
    "GenerationOptionsDifficulty",
    "GenerationOptionsQuantity",
    "GradeOption",
    "HealthResponse",
    "HealthResponseStatus",
    "HttpValidationError",
    "JudgedSearchResponse",
    "JudgmentResult",
    "JudgmentResultConfidence",
    "JudgmentResultVerdict",
    "LibraryCollectionResponse",
    "MetricResult",
    "MetricResultRating",
    "OpenAlexMetadata",
    "PaginatedResponsePresetResponse",
    "PaginationMeta",
    "PresetDefaultResponse",
    "PresetGroup",
    "PresetResponse",
    "RegisterResponse",
    "ResourceCard",
    "ResourceCardMetadata",
    "ResourceCardMetadata_Custom",
    "ResourceCardMetadata_Ddgs",
    "ResourceCardMetadata_Openalex",
    "ResourceCardMetadata_Youtube",
    "ResourceCardSource",
    "ResourceCardType",
    "ResourceFlag",
    "ResourceFlagCategory",
    "ResourceFlagSeverity",
    "SavedResourceListResponse",
    "SavedResourceResponse",
    "ServiceStatus",
    "ServiceStatusStatus",
    "SourceError",
    "SourceErrorSource",
    "SourceWeights",
    "SuggestedCollectionResponse",
    "TokenResponse",
    "UserResponse",
    "ValidationError",
    "ValidationErrorLocItem",
    "YoutubeMetadata",
]
