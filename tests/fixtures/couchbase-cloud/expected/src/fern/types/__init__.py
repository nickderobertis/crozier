



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .allow_list_entry import AllowListEntry
    from .allow_list_rules import AllowListRules
    from .allow_list_states import AllowListStates
    from .aws_instances import AwsInstances
    from .aws_provider_settings import AwsProviderSettings
    from .aws_regions import AwsRegions
    from .azure_instances import AzureInstances
    from .azure_provider_settings import AzureProviderSettings
    from .azure_regions import AzureRegions
    from .azure_volume_types import AzureVolumeTypes
    from .bucket_role import BucketRole
    from .bucket_role_types import BucketRoleTypes
    from .bucket_stats import BucketStats
    from .cidr import Cidr
    from .cloud import Cloud
    from .cloud_provider_settings import CloudProviderSettings
    from .cloud_status import CloudStatus
    from .cloud_summary import CloudSummary
    from .cloud_version import CloudVersion
    from .cloud_version_components import CloudVersionComponents
    from .cloud_version_components_default import CloudVersionComponentsDefault
    from .cluster import Cluster
    from .cluster_health import ClusterHealth
    from .cluster_health_response import ClusterHealthResponse
    from .cluster_status import ClusterStatus
    from .cluster_status_response import ClusterStatusResponse
    from .cluster_summary import ClusterSummary
    from .cluster_version import ClusterVersion
    from .cluster_version_components import ClusterVersionComponents
    from .cluster_versions import ClusterVersions
    from .conflict_resolution import ConflictResolution
    from .couchbase_bucket_spec import CouchbaseBucketSpec
    from .couchbase_services import CouchbaseServices
    from .create_cluster_request_support_package import CreateClusterRequestSupportPackage
    from .cursor import Cursor
    from .cursor_hrefs import CursorHrefs
    from .cursor_pages import CursorPages
    from .db_user_username import DbUserUsername
    from .get_certificate_response import GetCertificateResponse
    from .goof import Goof
    from .list_allow_list_response import ListAllowListResponse
    from .list_bucket_item import ListBucketItem
    from .list_buckets_response import ListBucketsResponse
    from .list_clouds_response import ListCloudsResponse
    from .list_clusters_response import ListClustersResponse
    from .list_database_users_response import ListDatabaseUsersResponse
    from .list_database_users_response_item import ListDatabaseUsersResponseItem
    from .list_projects_response import ListProjectsResponse
    from .list_users_response import ListUsersResponse
    from .list_users_response_item import ListUsersResponseItem
    from .node_stats import NodeStats
    from .project import Project
    from .provider import Provider
    from .regions import Regions
    from .server import Server
    from .server_aws import ServerAws
    from .server_azure import ServerAzure
    from .service_stats import ServiceStats
    from .status_ok import StatusOk
    from .support_package_type import SupportPackageType
    from .support_timezones import SupportTimezones
    from .update_allow_list_request import UpdateAllowListRequest
    from .update_bucket_spec import UpdateBucketSpec
    from .v3bucket_roles import V3BucketRoles
    from .v3cluster import V3Cluster
    from .v3cluster_list import V3ClusterList
    from .v3cluster_list_data import V3ClusterListData
    from .v3cluster_list_data_items import V3ClusterListDataItems
    from .v3cluster_place import V3ClusterPlace
    from .v3cluster_servers import V3ClusterServers
    from .v3cluster_status import V3ClusterStatus
    from .v3cluster_status_response import V3ClusterStatusResponse
    from .v3cluster_storage import V3ClusterStorage
    from .v3cluster_version import V3ClusterVersion
    from .v3cluster_version_components import V3ClusterVersionComponents
    from .v3couchbase_services import V3CouchbaseServices
    from .v3create_cluster_user_request_buckets import V3CreateClusterUserRequestBuckets
    from .v3environment import V3Environment
    from .v3place import V3Place
    from .v3place_hosted import V3PlaceHosted
    from .v3provider import V3Provider
    from .v3servers import V3Servers
    from .v3servers_storage import V3ServersStorage
    from .v3storage_type import V3StorageType
    from .v3support_package import V3SupportPackage
    from .v3support_package_timezones import V3SupportPackageTimezones
    from .v3support_package_type import V3SupportPackageType
    from .v3update_cluster_support_request_support_package import V3UpdateClusterSupportRequestSupportPackage
_dynamic_imports: typing.Dict[str, str] = {
    "AllowListEntry": ".allow_list_entry",
    "AllowListRules": ".allow_list_rules",
    "AllowListStates": ".allow_list_states",
    "AwsInstances": ".aws_instances",
    "AwsProviderSettings": ".aws_provider_settings",
    "AwsRegions": ".aws_regions",
    "AzureInstances": ".azure_instances",
    "AzureProviderSettings": ".azure_provider_settings",
    "AzureRegions": ".azure_regions",
    "AzureVolumeTypes": ".azure_volume_types",
    "BucketRole": ".bucket_role",
    "BucketRoleTypes": ".bucket_role_types",
    "BucketStats": ".bucket_stats",
    "Cidr": ".cidr",
    "Cloud": ".cloud",
    "CloudProviderSettings": ".cloud_provider_settings",
    "CloudStatus": ".cloud_status",
    "CloudSummary": ".cloud_summary",
    "CloudVersion": ".cloud_version",
    "CloudVersionComponents": ".cloud_version_components",
    "CloudVersionComponentsDefault": ".cloud_version_components_default",
    "Cluster": ".cluster",
    "ClusterHealth": ".cluster_health",
    "ClusterHealthResponse": ".cluster_health_response",
    "ClusterStatus": ".cluster_status",
    "ClusterStatusResponse": ".cluster_status_response",
    "ClusterSummary": ".cluster_summary",
    "ClusterVersion": ".cluster_version",
    "ClusterVersionComponents": ".cluster_version_components",
    "ClusterVersions": ".cluster_versions",
    "ConflictResolution": ".conflict_resolution",
    "CouchbaseBucketSpec": ".couchbase_bucket_spec",
    "CouchbaseServices": ".couchbase_services",
    "CreateClusterRequestSupportPackage": ".create_cluster_request_support_package",
    "Cursor": ".cursor",
    "CursorHrefs": ".cursor_hrefs",
    "CursorPages": ".cursor_pages",
    "DbUserUsername": ".db_user_username",
    "GetCertificateResponse": ".get_certificate_response",
    "Goof": ".goof",
    "ListAllowListResponse": ".list_allow_list_response",
    "ListBucketItem": ".list_bucket_item",
    "ListBucketsResponse": ".list_buckets_response",
    "ListCloudsResponse": ".list_clouds_response",
    "ListClustersResponse": ".list_clusters_response",
    "ListDatabaseUsersResponse": ".list_database_users_response",
    "ListDatabaseUsersResponseItem": ".list_database_users_response_item",
    "ListProjectsResponse": ".list_projects_response",
    "ListUsersResponse": ".list_users_response",
    "ListUsersResponseItem": ".list_users_response_item",
    "NodeStats": ".node_stats",
    "Project": ".project",
    "Provider": ".provider",
    "Regions": ".regions",
    "Server": ".server",
    "ServerAws": ".server_aws",
    "ServerAzure": ".server_azure",
    "ServiceStats": ".service_stats",
    "StatusOk": ".status_ok",
    "SupportPackageType": ".support_package_type",
    "SupportTimezones": ".support_timezones",
    "UpdateAllowListRequest": ".update_allow_list_request",
    "UpdateBucketSpec": ".update_bucket_spec",
    "V3BucketRoles": ".v3bucket_roles",
    "V3Cluster": ".v3cluster",
    "V3ClusterList": ".v3cluster_list",
    "V3ClusterListData": ".v3cluster_list_data",
    "V3ClusterListDataItems": ".v3cluster_list_data_items",
    "V3ClusterPlace": ".v3cluster_place",
    "V3ClusterServers": ".v3cluster_servers",
    "V3ClusterStatus": ".v3cluster_status",
    "V3ClusterStatusResponse": ".v3cluster_status_response",
    "V3ClusterStorage": ".v3cluster_storage",
    "V3ClusterVersion": ".v3cluster_version",
    "V3ClusterVersionComponents": ".v3cluster_version_components",
    "V3CouchbaseServices": ".v3couchbase_services",
    "V3CreateClusterUserRequestBuckets": ".v3create_cluster_user_request_buckets",
    "V3Environment": ".v3environment",
    "V3Place": ".v3place",
    "V3PlaceHosted": ".v3place_hosted",
    "V3Provider": ".v3provider",
    "V3Servers": ".v3servers",
    "V3ServersStorage": ".v3servers_storage",
    "V3StorageType": ".v3storage_type",
    "V3SupportPackage": ".v3support_package",
    "V3SupportPackageTimezones": ".v3support_package_timezones",
    "V3SupportPackageType": ".v3support_package_type",
    "V3UpdateClusterSupportRequestSupportPackage": ".v3update_cluster_support_request_support_package",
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
    "AllowListEntry",
    "AllowListRules",
    "AllowListStates",
    "AwsInstances",
    "AwsProviderSettings",
    "AwsRegions",
    "AzureInstances",
    "AzureProviderSettings",
    "AzureRegions",
    "AzureVolumeTypes",
    "BucketRole",
    "BucketRoleTypes",
    "BucketStats",
    "Cidr",
    "Cloud",
    "CloudProviderSettings",
    "CloudStatus",
    "CloudSummary",
    "CloudVersion",
    "CloudVersionComponents",
    "CloudVersionComponentsDefault",
    "Cluster",
    "ClusterHealth",
    "ClusterHealthResponse",
    "ClusterStatus",
    "ClusterStatusResponse",
    "ClusterSummary",
    "ClusterVersion",
    "ClusterVersionComponents",
    "ClusterVersions",
    "ConflictResolution",
    "CouchbaseBucketSpec",
    "CouchbaseServices",
    "CreateClusterRequestSupportPackage",
    "Cursor",
    "CursorHrefs",
    "CursorPages",
    "DbUserUsername",
    "GetCertificateResponse",
    "Goof",
    "ListAllowListResponse",
    "ListBucketItem",
    "ListBucketsResponse",
    "ListCloudsResponse",
    "ListClustersResponse",
    "ListDatabaseUsersResponse",
    "ListDatabaseUsersResponseItem",
    "ListProjectsResponse",
    "ListUsersResponse",
    "ListUsersResponseItem",
    "NodeStats",
    "Project",
    "Provider",
    "Regions",
    "Server",
    "ServerAws",
    "ServerAzure",
    "ServiceStats",
    "StatusOk",
    "SupportPackageType",
    "SupportTimezones",
    "UpdateAllowListRequest",
    "UpdateBucketSpec",
    "V3BucketRoles",
    "V3Cluster",
    "V3ClusterList",
    "V3ClusterListData",
    "V3ClusterListDataItems",
    "V3ClusterPlace",
    "V3ClusterServers",
    "V3ClusterStatus",
    "V3ClusterStatusResponse",
    "V3ClusterStorage",
    "V3ClusterVersion",
    "V3ClusterVersionComponents",
    "V3CouchbaseServices",
    "V3CreateClusterUserRequestBuckets",
    "V3Environment",
    "V3Place",
    "V3PlaceHosted",
    "V3Provider",
    "V3Servers",
    "V3ServersStorage",
    "V3StorageType",
    "V3SupportPackage",
    "V3SupportPackageTimezones",
    "V3SupportPackageType",
    "V3UpdateClusterSupportRequestSupportPackage",
]
