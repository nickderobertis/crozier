

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .v3cluster_place import V3ClusterPlace
from .v3cluster_servers import V3ClusterServers
from .v3cluster_version import V3ClusterVersion


class V3Cluster(UniversalBaseModel):
    id: str
    name: str
    tenant_id: typing_extensions.Annotated[str, FieldMetadata(alias="tenantId"), pydantic.Field(alias="tenantId")]
    project_id: typing_extensions.Annotated[str, FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")]
    created_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ]
    updated_at: typing_extensions.Annotated[
        dt.datetime, FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ]
    status: str
    version: V3ClusterVersion
    endpoints_srv: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endpointsSrv"), pydantic.Field(alias="endpointsSrv")
    ] = None
    environment: str
    place: V3ClusterPlace
    servers: typing.List[V3ClusterServers]
    availability_zones: typing_extensions.Annotated[
        typing.List[str], FieldMetadata(alias="availabilityZones"), pydantic.Field(alias="availabilityZones")
    ]
    support: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
