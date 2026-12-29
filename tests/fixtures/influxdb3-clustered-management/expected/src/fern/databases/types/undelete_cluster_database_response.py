

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.cluster_database_id import ClusterDatabaseId
from ...types.cluster_database_max_columns_per_table import ClusterDatabaseMaxColumnsPerTable
from ...types.cluster_database_max_tables import ClusterDatabaseMaxTables
from ...types.cluster_database_name import ClusterDatabaseName
from ...types.cluster_database_partition_template import ClusterDatabasePartitionTemplate
from ...types.cluster_database_retention_period import ClusterDatabaseRetentionPeriod


class UndeleteClusterDatabaseResponse(UniversalBaseModel):
    id: ClusterDatabaseId = pydantic.Field()
    """
    The ID of the database
    """

    name: ClusterDatabaseName
    max_tables: typing_extensions.Annotated[
        ClusterDatabaseMaxTables, FieldMetadata(alias="maxTables"), pydantic.Field(alias="maxTables")
    ]
    max_columns_per_table: typing_extensions.Annotated[
        ClusterDatabaseMaxColumnsPerTable,
        FieldMetadata(alias="maxColumnsPerTable"),
        pydantic.Field(alias="maxColumnsPerTable"),
    ]
    retention_period: typing_extensions.Annotated[
        typing.Optional[ClusterDatabaseRetentionPeriod],
        FieldMetadata(alias="retentionPeriod"),
        pydantic.Field(alias="retentionPeriod"),
    ] = None
    partition_template: typing_extensions.Annotated[
        typing.Optional[ClusterDatabasePartitionTemplate],
        FieldMetadata(alias="partitionTemplate"),
        pydantic.Field(alias="partitionTemplate"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
