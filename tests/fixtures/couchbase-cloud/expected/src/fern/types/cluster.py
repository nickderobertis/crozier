

import datetime as dt
import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .cluster_status import ClusterStatus
from .cluster_version import ClusterVersion


class Cluster(UniversalBaseModel):
    id: str
    name: str
    tenant_id: typing_extensions.Annotated[str, FieldMetadata(alias="tenantId"), pydantic.Field(alias="tenantId")]
    cloud_id: typing_extensions.Annotated[str, FieldMetadata(alias="cloudId"), pydantic.Field(alias="cloudId")]
    project_id: typing_extensions.Annotated[str, FieldMetadata(alias="projectId"), pydantic.Field(alias="projectId")]
    status: ClusterStatus
    resource_identifier: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="resourceIdentifier"),
        pydantic.Field(
            alias="resourceIdentifier", description="Resource identifier name linked with the Cloud Provider"
        ),
    ]
    """
    Resource identifier name linked with the Cloud Provider
    """

    created_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="createdAt"), pydantic.Field(alias="createdAt")
    ] = None
    updated_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="updatedAt"), pydantic.Field(alias="updatedAt")
    ] = None
    deployed_at: typing_extensions.Annotated[
        typing.Optional[dt.datetime], FieldMetadata(alias="deployedAt"), pydantic.Field(alias="deployedAt")
    ] = None
    version: typing.Optional[ClusterVersion] = None
    endpoints_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]], FieldMetadata(alias="endpointsURL"), pydantic.Field(alias="endpointsURL")
    ] = None
    private_endpoint_url: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="privateEndpointURL"),
        pydantic.Field(alias="privateEndpointURL"),
    ] = None
    endpoints_srv: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="endpointsSrv"), pydantic.Field(alias="endpointsSrv")
    ] = None
    private_endpoints_srv: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="privateEndpointsSrv"), pydantic.Field(alias="privateEndpointsSrv")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
