



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cluster_database_id import ClusterDatabaseId
    from .cluster_database_max_columns_per_table import ClusterDatabaseMaxColumnsPerTable
    from .cluster_database_max_tables import ClusterDatabaseMaxTables
    from .cluster_database_name import ClusterDatabaseName
    from .cluster_database_partition_template import ClusterDatabasePartitionTemplate
    from .cluster_database_partition_template_part import (
        ClusterDatabasePartitionTemplatePart,
        ClusterDatabasePartitionTemplatePart_Bucket,
        ClusterDatabasePartitionTemplatePart_Tag,
        ClusterDatabasePartitionTemplatePart_Time,
    )
    from .cluster_database_partition_template_part_bucket import ClusterDatabasePartitionTemplatePartBucket
    from .cluster_database_partition_template_part_bucket_value import ClusterDatabasePartitionTemplatePartBucketValue
    from .cluster_database_partition_template_part_tag_value import ClusterDatabasePartitionTemplatePartTagValue
    from .cluster_database_partition_template_part_time_format import ClusterDatabasePartitionTemplatePartTimeFormat
    from .cluster_database_retention_period import ClusterDatabaseRetentionPeriod
    from .cluster_database_table_name import ClusterDatabaseTableName
    from .database_token_access_token import DatabaseTokenAccessToken
    from .database_token_created_at import DatabaseTokenCreatedAt
    from .database_token_description import DatabaseTokenDescription
    from .database_token_expires_at import DatabaseTokenExpiresAt
    from .database_token_permission import DatabaseTokenPermission
    from .database_token_permission_action import DatabaseTokenPermissionAction
    from .database_token_permission_resource import DatabaseTokenPermissionResource
    from .database_token_permissions import DatabaseTokenPermissions
    from .database_token_resource_all_databases import DatabaseTokenResourceAllDatabases
    from .database_token_revoked_at import DatabaseTokenRevokedAt
    from .date_time_rfc3339 import DateTimeRfc3339
    from .error import Error
    from .uuid_v4 import UuidV4
_dynamic_imports: typing.Dict[str, str] = {
    "ClusterDatabaseId": ".cluster_database_id",
    "ClusterDatabaseMaxColumnsPerTable": ".cluster_database_max_columns_per_table",
    "ClusterDatabaseMaxTables": ".cluster_database_max_tables",
    "ClusterDatabaseName": ".cluster_database_name",
    "ClusterDatabasePartitionTemplate": ".cluster_database_partition_template",
    "ClusterDatabasePartitionTemplatePart": ".cluster_database_partition_template_part",
    "ClusterDatabasePartitionTemplatePartBucket": ".cluster_database_partition_template_part_bucket",
    "ClusterDatabasePartitionTemplatePartBucketValue": ".cluster_database_partition_template_part_bucket_value",
    "ClusterDatabasePartitionTemplatePartTagValue": ".cluster_database_partition_template_part_tag_value",
    "ClusterDatabasePartitionTemplatePartTimeFormat": ".cluster_database_partition_template_part_time_format",
    "ClusterDatabasePartitionTemplatePart_Bucket": ".cluster_database_partition_template_part",
    "ClusterDatabasePartitionTemplatePart_Tag": ".cluster_database_partition_template_part",
    "ClusterDatabasePartitionTemplatePart_Time": ".cluster_database_partition_template_part",
    "ClusterDatabaseRetentionPeriod": ".cluster_database_retention_period",
    "ClusterDatabaseTableName": ".cluster_database_table_name",
    "DatabaseTokenAccessToken": ".database_token_access_token",
    "DatabaseTokenCreatedAt": ".database_token_created_at",
    "DatabaseTokenDescription": ".database_token_description",
    "DatabaseTokenExpiresAt": ".database_token_expires_at",
    "DatabaseTokenPermission": ".database_token_permission",
    "DatabaseTokenPermissionAction": ".database_token_permission_action",
    "DatabaseTokenPermissionResource": ".database_token_permission_resource",
    "DatabaseTokenPermissions": ".database_token_permissions",
    "DatabaseTokenResourceAllDatabases": ".database_token_resource_all_databases",
    "DatabaseTokenRevokedAt": ".database_token_revoked_at",
    "DateTimeRfc3339": ".date_time_rfc3339",
    "Error": ".error",
    "UuidV4": ".uuid_v4",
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
    "ClusterDatabaseId",
    "ClusterDatabaseMaxColumnsPerTable",
    "ClusterDatabaseMaxTables",
    "ClusterDatabaseName",
    "ClusterDatabasePartitionTemplate",
    "ClusterDatabasePartitionTemplatePart",
    "ClusterDatabasePartitionTemplatePartBucket",
    "ClusterDatabasePartitionTemplatePartBucketValue",
    "ClusterDatabasePartitionTemplatePartTagValue",
    "ClusterDatabasePartitionTemplatePartTimeFormat",
    "ClusterDatabasePartitionTemplatePart_Bucket",
    "ClusterDatabasePartitionTemplatePart_Tag",
    "ClusterDatabasePartitionTemplatePart_Time",
    "ClusterDatabaseRetentionPeriod",
    "ClusterDatabaseTableName",
    "DatabaseTokenAccessToken",
    "DatabaseTokenCreatedAt",
    "DatabaseTokenDescription",
    "DatabaseTokenExpiresAt",
    "DatabaseTokenPermission",
    "DatabaseTokenPermissionAction",
    "DatabaseTokenPermissionResource",
    "DatabaseTokenPermissions",
    "DatabaseTokenResourceAllDatabases",
    "DatabaseTokenRevokedAt",
    "DateTimeRfc3339",
    "Error",
    "UuidV4",
]
