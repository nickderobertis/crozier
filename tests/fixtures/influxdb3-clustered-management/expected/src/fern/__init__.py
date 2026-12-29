



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ClusterDatabaseId,
        ClusterDatabaseMaxColumnsPerTable,
        ClusterDatabaseMaxTables,
        ClusterDatabaseName,
        ClusterDatabasePartitionTemplate,
        ClusterDatabasePartitionTemplatePart,
        ClusterDatabasePartitionTemplatePartBucket,
        ClusterDatabasePartitionTemplatePartBucketValue,
        ClusterDatabasePartitionTemplatePartTagValue,
        ClusterDatabasePartitionTemplatePartTimeFormat,
        ClusterDatabasePartitionTemplatePart_Bucket,
        ClusterDatabasePartitionTemplatePart_Tag,
        ClusterDatabasePartitionTemplatePart_Time,
        ClusterDatabaseRetentionPeriod,
        ClusterDatabaseTableName,
        DatabaseTokenAccessToken,
        DatabaseTokenCreatedAt,
        DatabaseTokenDescription,
        DatabaseTokenExpiresAt,
        DatabaseTokenPermission,
        DatabaseTokenPermissionAction,
        DatabaseTokenPermissionResource,
        DatabaseTokenPermissions,
        DatabaseTokenResourceAllDatabases,
        DatabaseTokenRevokedAt,
        DateTimeRfc3339,
        Error,
        UuidV4,
    )
    from .errors import (
        BadRequestError,
        ConflictError,
        ForbiddenError,
        InternalServerError,
        NotFoundError,
        UnauthorizedError,
    )
    from . import database_tokens, databases, tables
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .database_tokens import (
        CreateDatabaseTokenResponse,
        GetDatabaseTokenResponse,
        GetDatabaseTokensResponseItem,
        UpdateDatabaseTokenResponse,
    )
    from .databases import (
        CreateClusterDatabaseResponse,
        GetClusterDatabasesResponseItem,
        RenameClusterDatabaseResponse,
        UndeleteClusterDatabaseResponse,
        UpdateClusterDatabaseResponse,
    )
    from .environment import FernApiEnvironment
    from .tables import (
        CreateClusterDatabaseTableResponse,
        RenameClusterDatabaseTableResponse,
        UndeleteClusterDatabaseTableResponse,
    )
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ClusterDatabaseId": ".types",
    "ClusterDatabaseMaxColumnsPerTable": ".types",
    "ClusterDatabaseMaxTables": ".types",
    "ClusterDatabaseName": ".types",
    "ClusterDatabasePartitionTemplate": ".types",
    "ClusterDatabasePartitionTemplatePart": ".types",
    "ClusterDatabasePartitionTemplatePartBucket": ".types",
    "ClusterDatabasePartitionTemplatePartBucketValue": ".types",
    "ClusterDatabasePartitionTemplatePartTagValue": ".types",
    "ClusterDatabasePartitionTemplatePartTimeFormat": ".types",
    "ClusterDatabasePartitionTemplatePart_Bucket": ".types",
    "ClusterDatabasePartitionTemplatePart_Tag": ".types",
    "ClusterDatabasePartitionTemplatePart_Time": ".types",
    "ClusterDatabaseRetentionPeriod": ".types",
    "ClusterDatabaseTableName": ".types",
    "ConflictError": ".errors",
    "CreateClusterDatabaseResponse": ".databases",
    "CreateClusterDatabaseTableResponse": ".tables",
    "CreateDatabaseTokenResponse": ".database_tokens",
    "DatabaseTokenAccessToken": ".types",
    "DatabaseTokenCreatedAt": ".types",
    "DatabaseTokenDescription": ".types",
    "DatabaseTokenExpiresAt": ".types",
    "DatabaseTokenPermission": ".types",
    "DatabaseTokenPermissionAction": ".types",
    "DatabaseTokenPermissionResource": ".types",
    "DatabaseTokenPermissions": ".types",
    "DatabaseTokenResourceAllDatabases": ".types",
    "DatabaseTokenRevokedAt": ".types",
    "DateTimeRfc3339": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "ForbiddenError": ".errors",
    "GetClusterDatabasesResponseItem": ".databases",
    "GetDatabaseTokenResponse": ".database_tokens",
    "GetDatabaseTokensResponseItem": ".database_tokens",
    "InternalServerError": ".errors",
    "NotFoundError": ".errors",
    "RenameClusterDatabaseResponse": ".databases",
    "RenameClusterDatabaseTableResponse": ".tables",
    "UnauthorizedError": ".errors",
    "UndeleteClusterDatabaseResponse": ".databases",
    "UndeleteClusterDatabaseTableResponse": ".tables",
    "UpdateClusterDatabaseResponse": ".databases",
    "UpdateDatabaseTokenResponse": ".database_tokens",
    "UuidV4": ".types",
    "__version__": ".version",
    "database_tokens": ".database_tokens",
    "databases": ".databases",
    "tables": ".tables",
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
    "AsyncFernApi",
    "BadRequestError",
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
    "ConflictError",
    "CreateClusterDatabaseResponse",
    "CreateClusterDatabaseTableResponse",
    "CreateDatabaseTokenResponse",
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
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "ForbiddenError",
    "GetClusterDatabasesResponseItem",
    "GetDatabaseTokenResponse",
    "GetDatabaseTokensResponseItem",
    "InternalServerError",
    "NotFoundError",
    "RenameClusterDatabaseResponse",
    "RenameClusterDatabaseTableResponse",
    "UnauthorizedError",
    "UndeleteClusterDatabaseResponse",
    "UndeleteClusterDatabaseTableResponse",
    "UpdateClusterDatabaseResponse",
    "UpdateDatabaseTokenResponse",
    "UuidV4",
    "__version__",
    "database_tokens",
    "databases",
    "tables",
]
