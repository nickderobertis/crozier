



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_external_config_response import GetExternalConfigResponse
    from .get_external_config_response_limits import GetExternalConfigResponseLimits
    from .get_external_config_response_services import GetExternalConfigResponseServices
    from .get_external_config_response_services_web_browser import GetExternalConfigResponseServicesWebBrowser
    from .get_external_config_response_services_web_search import GetExternalConfigResponseServicesWebSearch
    from .post_external_analyze_request_analysis_type import PostExternalAnalyzeRequestAnalysisType
    from .post_external_analyze_request_sources_item import PostExternalAnalyzeRequestSourcesItem
    from .post_external_analyze_request_sources_item_type import PostExternalAnalyzeRequestSourcesItemType
    from .post_external_analyze_request_sources_item_type_type import PostExternalAnalyzeRequestSourcesItemTypeType
    from .post_external_analyze_response import PostExternalAnalyzeResponse
    from .post_external_analyze_response_sources_item import PostExternalAnalyzeResponseSourcesItem
    from .post_external_browse_request_extraction_type import PostExternalBrowseRequestExtractionType
    from .post_external_browse_response import PostExternalBrowseResponse
    from .post_external_browse_response_metadata import PostExternalBrowseResponseMetadata
    from .post_external_search_request_provider import PostExternalSearchRequestProvider
    from .post_external_search_response import PostExternalSearchResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetExternalConfigResponse": ".get_external_config_response",
    "GetExternalConfigResponseLimits": ".get_external_config_response_limits",
    "GetExternalConfigResponseServices": ".get_external_config_response_services",
    "GetExternalConfigResponseServicesWebBrowser": ".get_external_config_response_services_web_browser",
    "GetExternalConfigResponseServicesWebSearch": ".get_external_config_response_services_web_search",
    "PostExternalAnalyzeRequestAnalysisType": ".post_external_analyze_request_analysis_type",
    "PostExternalAnalyzeRequestSourcesItem": ".post_external_analyze_request_sources_item",
    "PostExternalAnalyzeRequestSourcesItemType": ".post_external_analyze_request_sources_item_type",
    "PostExternalAnalyzeRequestSourcesItemTypeType": ".post_external_analyze_request_sources_item_type_type",
    "PostExternalAnalyzeResponse": ".post_external_analyze_response",
    "PostExternalAnalyzeResponseSourcesItem": ".post_external_analyze_response_sources_item",
    "PostExternalBrowseRequestExtractionType": ".post_external_browse_request_extraction_type",
    "PostExternalBrowseResponse": ".post_external_browse_response",
    "PostExternalBrowseResponseMetadata": ".post_external_browse_response_metadata",
    "PostExternalSearchRequestProvider": ".post_external_search_request_provider",
    "PostExternalSearchResponse": ".post_external_search_response",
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
    "GetExternalConfigResponse",
    "GetExternalConfigResponseLimits",
    "GetExternalConfigResponseServices",
    "GetExternalConfigResponseServicesWebBrowser",
    "GetExternalConfigResponseServicesWebSearch",
    "PostExternalAnalyzeRequestAnalysisType",
    "PostExternalAnalyzeRequestSourcesItem",
    "PostExternalAnalyzeRequestSourcesItemType",
    "PostExternalAnalyzeRequestSourcesItemTypeType",
    "PostExternalAnalyzeResponse",
    "PostExternalAnalyzeResponseSourcesItem",
    "PostExternalBrowseRequestExtractionType",
    "PostExternalBrowseResponse",
    "PostExternalBrowseResponseMetadata",
    "PostExternalSearchRequestProvider",
    "PostExternalSearchResponse",
]
