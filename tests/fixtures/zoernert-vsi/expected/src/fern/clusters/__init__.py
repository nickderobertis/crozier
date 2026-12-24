



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        DeleteClustersCollectionsIdClusterResponse,
        DeleteClustersIdResponse,
        GetClustersAnalyticsBridgesResponse,
        GetClustersAnalyticsBridgesResponseData,
        GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem,
        GetClustersAnalyticsOverlapsResponse,
        GetClustersAnalyticsOverlapsResponseData,
        GetClustersAnalyticsOverlapsResponseDataOverlapsItem,
        GetClustersContentAnalysisCollectionIdResponse,
        GetClustersContentAnalysisCollectionIdResponseData,
        GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata,
        GetClustersContentAnalysisCollectionIdResponseDataClustersItem,
        GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem,
        GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats,
        GetClustersForCollectionCollectionIdResponse,
        GetClustersHealthResponse,
        GetClustersHealthResponseData,
        GetClustersHealthResponseDataClustersItem,
        GetClustersHealthResponseDataClustersItemStatus,
        GetClustersIdResponse,
        GetClustersIdStatsResponse,
        GetClustersIntelligenceSuggestionsCollectionIdResponse,
        GetClustersIntelligenceSuggestionsCollectionIdResponseData,
        GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem,
        GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType,
        GetClustersResponse,
        PostClustersAutoGenerateCollectionIdResponse,
        PostClustersClusterIdSplitResponse,
        PostClustersClusterIdSplitResponseData,
        PostClustersIdCollectionsCollectionIdResponse,
        PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
        PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponseData,
        PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
        PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData,
        PostClustersMergeResponse,
        PostClustersMergeResponseData,
        PostClustersRebalanceResponse,
        PostClustersRebalanceResponseData,
        PostClustersRequestType,
        PostClustersResponse,
        PutClustersIdResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteClustersCollectionsIdClusterResponse": ".types",
    "DeleteClustersIdResponse": ".types",
    "GetClustersAnalyticsBridgesResponse": ".types",
    "GetClustersAnalyticsBridgesResponseData": ".types",
    "GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem": ".types",
    "GetClustersAnalyticsOverlapsResponse": ".types",
    "GetClustersAnalyticsOverlapsResponseData": ".types",
    "GetClustersAnalyticsOverlapsResponseDataOverlapsItem": ".types",
    "GetClustersContentAnalysisCollectionIdResponse": ".types",
    "GetClustersContentAnalysisCollectionIdResponseData": ".types",
    "GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata": ".types",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItem": ".types",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem": ".types",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats": ".types",
    "GetClustersForCollectionCollectionIdResponse": ".types",
    "GetClustersHealthResponse": ".types",
    "GetClustersHealthResponseData": ".types",
    "GetClustersHealthResponseDataClustersItem": ".types",
    "GetClustersHealthResponseDataClustersItemStatus": ".types",
    "GetClustersIdResponse": ".types",
    "GetClustersIdStatsResponse": ".types",
    "GetClustersIntelligenceSuggestionsCollectionIdResponse": ".types",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseData": ".types",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem": ".types",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType": ".types",
    "GetClustersResponse": ".types",
    "PostClustersAutoGenerateCollectionIdResponse": ".types",
    "PostClustersClusterIdSplitResponse": ".types",
    "PostClustersClusterIdSplitResponseData": ".types",
    "PostClustersIdCollectionsCollectionIdResponse": ".types",
    "PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse": ".types",
    "PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponseData": ".types",
    "PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse": ".types",
    "PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData": ".types",
    "PostClustersMergeResponse": ".types",
    "PostClustersMergeResponseData": ".types",
    "PostClustersRebalanceResponse": ".types",
    "PostClustersRebalanceResponseData": ".types",
    "PostClustersRequestType": ".types",
    "PostClustersResponse": ".types",
    "PutClustersIdResponse": ".types",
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
    "DeleteClustersCollectionsIdClusterResponse",
    "DeleteClustersIdResponse",
    "GetClustersAnalyticsBridgesResponse",
    "GetClustersAnalyticsBridgesResponseData",
    "GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem",
    "GetClustersAnalyticsOverlapsResponse",
    "GetClustersAnalyticsOverlapsResponseData",
    "GetClustersAnalyticsOverlapsResponseDataOverlapsItem",
    "GetClustersContentAnalysisCollectionIdResponse",
    "GetClustersContentAnalysisCollectionIdResponseData",
    "GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItem",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats",
    "GetClustersForCollectionCollectionIdResponse",
    "GetClustersHealthResponse",
    "GetClustersHealthResponseData",
    "GetClustersHealthResponseDataClustersItem",
    "GetClustersHealthResponseDataClustersItemStatus",
    "GetClustersIdResponse",
    "GetClustersIdStatsResponse",
    "GetClustersIntelligenceSuggestionsCollectionIdResponse",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseData",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType",
    "GetClustersResponse",
    "PostClustersAutoGenerateCollectionIdResponse",
    "PostClustersClusterIdSplitResponse",
    "PostClustersClusterIdSplitResponseData",
    "PostClustersIdCollectionsCollectionIdResponse",
    "PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse",
    "PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponseData",
    "PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse",
    "PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData",
    "PostClustersMergeResponse",
    "PostClustersMergeResponseData",
    "PostClustersRebalanceResponse",
    "PostClustersRebalanceResponseData",
    "PostClustersRequestType",
    "PostClustersResponse",
    "PutClustersIdResponse",
]
