

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from ...types.cluster_database_name import ClusterDatabaseName
from ...types.cluster_database_partition_template import ClusterDatabasePartitionTemplate
from ...types.cluster_database_table_name import ClusterDatabaseTableName


class UndeleteClusterDatabaseTableResponse(UniversalBaseModel):
    database_name: typing_extensions.Annotated[
        ClusterDatabaseName,
        FieldMetadata(alias="databaseName"),
        pydantic.Field(alias="databaseName", description="The name of the database that the table belongs to"),
    ]
    """
    The name of the database that the table belongs to
    """

    id: int = pydantic.Field()
    """
    The ID of the table
    """

    name: ClusterDatabaseTableName = pydantic.Field()
    """
    The name of the table
    """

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
