



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cluster import Cluster
    from .cluster_cluster_type import ClusterClusterType
    from .cluster_stats import ClusterStats
    from .collection import Collection
    from .collection_stats import CollectionStats
    from .document import Document
    from .file_info import FileInfo
    from .qa_response import QaResponse
    from .qa_response_sources_item import QaResponseSourcesItem
    from .search_result import SearchResult
    from .system_health import SystemHealth
    from .system_health_database import SystemHealthDatabase
    from .system_health_embeddings import SystemHealthEmbeddings
    from .system_health_qdrant import SystemHealthQdrant
    from .usage_metric import UsageMetric
    from .usage_stats import UsageStats
    from .usage_stats_billing_period import UsageStatsBillingPeriod
    from .user import User
    from .user_tier import UserTier
_dynamic_imports: typing.Dict[str, str] = {
    "Cluster": ".cluster",
    "ClusterClusterType": ".cluster_cluster_type",
    "ClusterStats": ".cluster_stats",
    "Collection": ".collection",
    "CollectionStats": ".collection_stats",
    "Document": ".document",
    "FileInfo": ".file_info",
    "QaResponse": ".qa_response",
    "QaResponseSourcesItem": ".qa_response_sources_item",
    "SearchResult": ".search_result",
    "SystemHealth": ".system_health",
    "SystemHealthDatabase": ".system_health_database",
    "SystemHealthEmbeddings": ".system_health_embeddings",
    "SystemHealthQdrant": ".system_health_qdrant",
    "UsageMetric": ".usage_metric",
    "UsageStats": ".usage_stats",
    "UsageStatsBillingPeriod": ".usage_stats_billing_period",
    "User": ".user",
    "UserTier": ".user_tier",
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
    "Cluster",
    "ClusterClusterType",
    "ClusterStats",
    "Collection",
    "CollectionStats",
    "Document",
    "FileInfo",
    "QaResponse",
    "QaResponseSourcesItem",
    "SearchResult",
    "SystemHealth",
    "SystemHealthDatabase",
    "SystemHealthEmbeddings",
    "SystemHealthQdrant",
    "UsageMetric",
    "UsageStats",
    "UsageStatsBillingPeriod",
    "User",
    "UserTier",
]
