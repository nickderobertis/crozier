



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_clusters_collections_id_cluster_response import DeleteClustersCollectionsIdClusterResponse
    from .delete_clusters_id_response import DeleteClustersIdResponse
    from .get_clusters_analytics_bridges_response import GetClustersAnalyticsBridgesResponse
    from .get_clusters_analytics_bridges_response_data import GetClustersAnalyticsBridgesResponseData
    from .get_clusters_analytics_bridges_response_data_bridge_documents_item import (
        GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem,
    )
    from .get_clusters_analytics_overlaps_response import GetClustersAnalyticsOverlapsResponse
    from .get_clusters_analytics_overlaps_response_data import GetClustersAnalyticsOverlapsResponseData
    from .get_clusters_analytics_overlaps_response_data_overlaps_item import (
        GetClustersAnalyticsOverlapsResponseDataOverlapsItem,
    )
    from .get_clusters_content_analysis_collection_id_response import GetClustersContentAnalysisCollectionIdResponse
    from .get_clusters_content_analysis_collection_id_response_data import (
        GetClustersContentAnalysisCollectionIdResponseData,
    )
    from .get_clusters_content_analysis_collection_id_response_data_analysis_metadata import (
        GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata,
    )
    from .get_clusters_content_analysis_collection_id_response_data_clusters_item import (
        GetClustersContentAnalysisCollectionIdResponseDataClustersItem,
    )
    from .get_clusters_content_analysis_collection_id_response_data_clusters_item_documents_item import (
        GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem,
    )
    from .get_clusters_content_analysis_collection_id_response_data_clusters_item_stats import (
        GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats,
    )
    from .get_clusters_for_collection_collection_id_response import GetClustersForCollectionCollectionIdResponse
    from .get_clusters_health_response import GetClustersHealthResponse
    from .get_clusters_health_response_data import GetClustersHealthResponseData
    from .get_clusters_health_response_data_clusters_item import GetClustersHealthResponseDataClustersItem
    from .get_clusters_health_response_data_clusters_item_status import GetClustersHealthResponseDataClustersItemStatus
    from .get_clusters_id_response import GetClustersIdResponse
    from .get_clusters_id_stats_response import GetClustersIdStatsResponse
    from .get_clusters_intelligence_suggestions_collection_id_response import (
        GetClustersIntelligenceSuggestionsCollectionIdResponse,
    )
    from .get_clusters_intelligence_suggestions_collection_id_response_data import (
        GetClustersIntelligenceSuggestionsCollectionIdResponseData,
    )
    from .get_clusters_intelligence_suggestions_collection_id_response_data_suggestions_item import (
        GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem,
    )
    from .get_clusters_intelligence_suggestions_collection_id_response_data_suggestions_item_type import (
        GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType,
    )
    from .get_clusters_response import GetClustersResponse
    from .post_clusters_auto_generate_collection_id_response import PostClustersAutoGenerateCollectionIdResponse
    from .post_clusters_cluster_id_split_response import PostClustersClusterIdSplitResponse
    from .post_clusters_cluster_id_split_response_data import PostClustersClusterIdSplitResponseData
    from .post_clusters_id_collections_collection_id_response import PostClustersIdCollectionsCollectionIdResponse
    from .post_clusters_intelligence_suggestions_suggestion_id_accept_response import (
        PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse,
    )
    from .post_clusters_intelligence_suggestions_suggestion_id_accept_response_data import (
        PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponseData,
    )
    from .post_clusters_intelligence_suggestions_suggestion_id_dismiss_response import (
        PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse,
    )
    from .post_clusters_intelligence_suggestions_suggestion_id_dismiss_response_data import (
        PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData,
    )
    from .post_clusters_merge_response import PostClustersMergeResponse
    from .post_clusters_merge_response_data import PostClustersMergeResponseData
    from .post_clusters_rebalance_response import PostClustersRebalanceResponse
    from .post_clusters_rebalance_response_data import PostClustersRebalanceResponseData
    from .post_clusters_request_type import PostClustersRequestType
    from .post_clusters_response import PostClustersResponse
    from .put_clusters_id_response import PutClustersIdResponse
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteClustersCollectionsIdClusterResponse": ".delete_clusters_collections_id_cluster_response",
    "DeleteClustersIdResponse": ".delete_clusters_id_response",
    "GetClustersAnalyticsBridgesResponse": ".get_clusters_analytics_bridges_response",
    "GetClustersAnalyticsBridgesResponseData": ".get_clusters_analytics_bridges_response_data",
    "GetClustersAnalyticsBridgesResponseDataBridgeDocumentsItem": ".get_clusters_analytics_bridges_response_data_bridge_documents_item",
    "GetClustersAnalyticsOverlapsResponse": ".get_clusters_analytics_overlaps_response",
    "GetClustersAnalyticsOverlapsResponseData": ".get_clusters_analytics_overlaps_response_data",
    "GetClustersAnalyticsOverlapsResponseDataOverlapsItem": ".get_clusters_analytics_overlaps_response_data_overlaps_item",
    "GetClustersContentAnalysisCollectionIdResponse": ".get_clusters_content_analysis_collection_id_response",
    "GetClustersContentAnalysisCollectionIdResponseData": ".get_clusters_content_analysis_collection_id_response_data",
    "GetClustersContentAnalysisCollectionIdResponseDataAnalysisMetadata": ".get_clusters_content_analysis_collection_id_response_data_analysis_metadata",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItem": ".get_clusters_content_analysis_collection_id_response_data_clusters_item",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItemDocumentsItem": ".get_clusters_content_analysis_collection_id_response_data_clusters_item_documents_item",
    "GetClustersContentAnalysisCollectionIdResponseDataClustersItemStats": ".get_clusters_content_analysis_collection_id_response_data_clusters_item_stats",
    "GetClustersForCollectionCollectionIdResponse": ".get_clusters_for_collection_collection_id_response",
    "GetClustersHealthResponse": ".get_clusters_health_response",
    "GetClustersHealthResponseData": ".get_clusters_health_response_data",
    "GetClustersHealthResponseDataClustersItem": ".get_clusters_health_response_data_clusters_item",
    "GetClustersHealthResponseDataClustersItemStatus": ".get_clusters_health_response_data_clusters_item_status",
    "GetClustersIdResponse": ".get_clusters_id_response",
    "GetClustersIdStatsResponse": ".get_clusters_id_stats_response",
    "GetClustersIntelligenceSuggestionsCollectionIdResponse": ".get_clusters_intelligence_suggestions_collection_id_response",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseData": ".get_clusters_intelligence_suggestions_collection_id_response_data",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItem": ".get_clusters_intelligence_suggestions_collection_id_response_data_suggestions_item",
    "GetClustersIntelligenceSuggestionsCollectionIdResponseDataSuggestionsItemType": ".get_clusters_intelligence_suggestions_collection_id_response_data_suggestions_item_type",
    "GetClustersResponse": ".get_clusters_response",
    "PostClustersAutoGenerateCollectionIdResponse": ".post_clusters_auto_generate_collection_id_response",
    "PostClustersClusterIdSplitResponse": ".post_clusters_cluster_id_split_response",
    "PostClustersClusterIdSplitResponseData": ".post_clusters_cluster_id_split_response_data",
    "PostClustersIdCollectionsCollectionIdResponse": ".post_clusters_id_collections_collection_id_response",
    "PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponse": ".post_clusters_intelligence_suggestions_suggestion_id_accept_response",
    "PostClustersIntelligenceSuggestionsSuggestionIdAcceptResponseData": ".post_clusters_intelligence_suggestions_suggestion_id_accept_response_data",
    "PostClustersIntelligenceSuggestionsSuggestionIdDismissResponse": ".post_clusters_intelligence_suggestions_suggestion_id_dismiss_response",
    "PostClustersIntelligenceSuggestionsSuggestionIdDismissResponseData": ".post_clusters_intelligence_suggestions_suggestion_id_dismiss_response_data",
    "PostClustersMergeResponse": ".post_clusters_merge_response",
    "PostClustersMergeResponseData": ".post_clusters_merge_response_data",
    "PostClustersRebalanceResponse": ".post_clusters_rebalance_response",
    "PostClustersRebalanceResponseData": ".post_clusters_rebalance_response_data",
    "PostClustersRequestType": ".post_clusters_request_type",
    "PostClustersResponse": ".post_clusters_response",
    "PutClustersIdResponse": ".put_clusters_id_response",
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
