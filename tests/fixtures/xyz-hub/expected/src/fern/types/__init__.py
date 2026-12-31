



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .aws_lambda import AwsLambda
    from .branch import Branch
    from .cache_profile import CacheProfile
    from .changeset import Changeset
    from .changeset_collection import ChangesetCollection
    from .changeset_statistics_response import ChangesetStatisticsResponse
    from .changeset_statistics_response_max_version import ChangesetStatisticsResponseMaxVersion
    from .changeset_statistics_response_min_version import ChangesetStatisticsResponseMinVersion
    from .compact_changeset import CompactChangeset
    from .connector import Connector
    from .connector_config import ConnectorConfig
    from .connector_config_connection_settings import ConnectorConfigConnectionSettings
    from .connector_config_default_event_types_item import ConnectorConfigDefaultEventTypesItem
    from .connector_config_remote_function import ConnectorConfigRemoteFunction
    from .connector_config_remote_function_type import ConnectorConfigRemoteFunctionType
    from .copyright import Copyright
    from .data_reference import DataReference
    from .data_reference_list import DataReferenceList
    from .dataset_description import DatasetDescription
    from .dataset_description_type import DatasetDescriptionType
    from .error import Error
    from .estimated import Estimated
    from .extension import Extension
    from .feature import Feature
    from .feature_collection import FeatureCollection
    from .feature_collection_iterable import FeatureCollectionIterable
    from .feature_collection_modification import FeatureCollectionModification
    from .feature_modification import FeatureModification
    from .feature_modification_list import FeatureModificationList
    from .feature_properties import FeatureProperties
    from .geo_json import GeoJson, GeoJson_Feature, GeoJson_FeatureCollection, GeoJson_Geometry
    from .geometry import Geometry
    from .http import Http
    from .job import Job
    from .line_string import LineString
    from .multi_line_string import MultiLineString
    from .multi_point import MultiPoint
    from .multi_polygon import MultiPolygon
    from .namespace import Namespace
    from .on_feature_exists import OnFeatureExists
    from .on_feature_not_exists import OnFeatureNotExists
    from .on_merge_conflict import OnMergeConflict
    from .point import Point
    from .polygon import Polygon
    from .remote_function_config import RemoteFunctionConfig
    from .remote_function_config_type import RemoteFunctionConfigType
    from .searchable_properties import SearchableProperties
    from .space import Space
    from .space_client_info import SpaceClientInfo
    from .space_license import SpaceLicense
    from .space_storage import SpaceStorage
    from .space_storage_params import SpaceStorageParams
    from .spatial_filter import SpatialFilter
    from .statistics import Statistics
    from .statistics_bbox import StatisticsBbox
    from .statistics_content_updated_at import StatisticsContentUpdatedAt
    from .statistics_count import StatisticsCount
    from .statistics_data_size import StatisticsDataSize
    from .statistics_geometry_types import StatisticsGeometryTypes
    from .statistics_max_version import StatisticsMaxVersion
    from .statistics_min_version import StatisticsMinVersion
    from .statistics_properties import StatisticsProperties
    from .statistics_properties_value_item import StatisticsPropertiesValueItem
    from .storage_capabilities import StorageCapabilities
    from .subscription import Subscription
    from .subscription_config import SubscriptionConfig
    from .subscription_config_type import SubscriptionConfigType
    from .subscription_filters import SubscriptionFilters
    from .subscription_status import SubscriptionStatus
    from .tag import Tag
_dynamic_imports: typing.Dict[str, str] = {
    "AwsLambda": ".aws_lambda",
    "Branch": ".branch",
    "CacheProfile": ".cache_profile",
    "Changeset": ".changeset",
    "ChangesetCollection": ".changeset_collection",
    "ChangesetStatisticsResponse": ".changeset_statistics_response",
    "ChangesetStatisticsResponseMaxVersion": ".changeset_statistics_response_max_version",
    "ChangesetStatisticsResponseMinVersion": ".changeset_statistics_response_min_version",
    "CompactChangeset": ".compact_changeset",
    "Connector": ".connector",
    "ConnectorConfig": ".connector_config",
    "ConnectorConfigConnectionSettings": ".connector_config_connection_settings",
    "ConnectorConfigDefaultEventTypesItem": ".connector_config_default_event_types_item",
    "ConnectorConfigRemoteFunction": ".connector_config_remote_function",
    "ConnectorConfigRemoteFunctionType": ".connector_config_remote_function_type",
    "Copyright": ".copyright",
    "DataReference": ".data_reference",
    "DataReferenceList": ".data_reference_list",
    "DatasetDescription": ".dataset_description",
    "DatasetDescriptionType": ".dataset_description_type",
    "Error": ".error",
    "Estimated": ".estimated",
    "Extension": ".extension",
    "Feature": ".feature",
    "FeatureCollection": ".feature_collection",
    "FeatureCollectionIterable": ".feature_collection_iterable",
    "FeatureCollectionModification": ".feature_collection_modification",
    "FeatureModification": ".feature_modification",
    "FeatureModificationList": ".feature_modification_list",
    "FeatureProperties": ".feature_properties",
    "GeoJson": ".geo_json",
    "GeoJson_Feature": ".geo_json",
    "GeoJson_FeatureCollection": ".geo_json",
    "GeoJson_Geometry": ".geo_json",
    "Geometry": ".geometry",
    "Http": ".http",
    "Job": ".job",
    "LineString": ".line_string",
    "MultiLineString": ".multi_line_string",
    "MultiPoint": ".multi_point",
    "MultiPolygon": ".multi_polygon",
    "Namespace": ".namespace",
    "OnFeatureExists": ".on_feature_exists",
    "OnFeatureNotExists": ".on_feature_not_exists",
    "OnMergeConflict": ".on_merge_conflict",
    "Point": ".point",
    "Polygon": ".polygon",
    "RemoteFunctionConfig": ".remote_function_config",
    "RemoteFunctionConfigType": ".remote_function_config_type",
    "SearchableProperties": ".searchable_properties",
    "Space": ".space",
    "SpaceClientInfo": ".space_client_info",
    "SpaceLicense": ".space_license",
    "SpaceStorage": ".space_storage",
    "SpaceStorageParams": ".space_storage_params",
    "SpatialFilter": ".spatial_filter",
    "Statistics": ".statistics",
    "StatisticsBbox": ".statistics_bbox",
    "StatisticsContentUpdatedAt": ".statistics_content_updated_at",
    "StatisticsCount": ".statistics_count",
    "StatisticsDataSize": ".statistics_data_size",
    "StatisticsGeometryTypes": ".statistics_geometry_types",
    "StatisticsMaxVersion": ".statistics_max_version",
    "StatisticsMinVersion": ".statistics_min_version",
    "StatisticsProperties": ".statistics_properties",
    "StatisticsPropertiesValueItem": ".statistics_properties_value_item",
    "StorageCapabilities": ".storage_capabilities",
    "Subscription": ".subscription",
    "SubscriptionConfig": ".subscription_config",
    "SubscriptionConfigType": ".subscription_config_type",
    "SubscriptionFilters": ".subscription_filters",
    "SubscriptionStatus": ".subscription_status",
    "Tag": ".tag",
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
    "AwsLambda",
    "Branch",
    "CacheProfile",
    "Changeset",
    "ChangesetCollection",
    "ChangesetStatisticsResponse",
    "ChangesetStatisticsResponseMaxVersion",
    "ChangesetStatisticsResponseMinVersion",
    "CompactChangeset",
    "Connector",
    "ConnectorConfig",
    "ConnectorConfigConnectionSettings",
    "ConnectorConfigDefaultEventTypesItem",
    "ConnectorConfigRemoteFunction",
    "ConnectorConfigRemoteFunctionType",
    "Copyright",
    "DataReference",
    "DataReferenceList",
    "DatasetDescription",
    "DatasetDescriptionType",
    "Error",
    "Estimated",
    "Extension",
    "Feature",
    "FeatureCollection",
    "FeatureCollectionIterable",
    "FeatureCollectionModification",
    "FeatureModification",
    "FeatureModificationList",
    "FeatureProperties",
    "GeoJson",
    "GeoJson_Feature",
    "GeoJson_FeatureCollection",
    "GeoJson_Geometry",
    "Geometry",
    "Http",
    "Job",
    "LineString",
    "MultiLineString",
    "MultiPoint",
    "MultiPolygon",
    "Namespace",
    "OnFeatureExists",
    "OnFeatureNotExists",
    "OnMergeConflict",
    "Point",
    "Polygon",
    "RemoteFunctionConfig",
    "RemoteFunctionConfigType",
    "SearchableProperties",
    "Space",
    "SpaceClientInfo",
    "SpaceLicense",
    "SpaceStorage",
    "SpaceStorageParams",
    "SpatialFilter",
    "Statistics",
    "StatisticsBbox",
    "StatisticsContentUpdatedAt",
    "StatisticsCount",
    "StatisticsDataSize",
    "StatisticsGeometryTypes",
    "StatisticsMaxVersion",
    "StatisticsMinVersion",
    "StatisticsProperties",
    "StatisticsPropertiesValueItem",
    "StorageCapabilities",
    "Subscription",
    "SubscriptionConfig",
    "SubscriptionConfigType",
    "SubscriptionFilters",
    "SubscriptionStatus",
    "Tag",
]
