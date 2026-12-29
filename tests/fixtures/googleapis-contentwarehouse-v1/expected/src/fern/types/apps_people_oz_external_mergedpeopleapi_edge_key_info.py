

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_edge_key_info_container_type import (
    AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfoContainerType,
)
from .apps_people_oz_external_mergedpeopleapi_edge_key_info_extension_data import (
    AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfoExtensionData,
)


class AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfo(UniversalBaseModel):
    container_id: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="containerId"),
        pydantic.Field(
            alias="containerId",
            description="The container ID of the entity this field creates a join to. See `SourceIdentity.id`.",
        ),
    ] = None
    """
    The container ID of the entity this field creates a join to. See `SourceIdentity.id`.
    """

    container_type: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfoContainerType],
        FieldMetadata(alias="containerType"),
        pydantic.Field(
            alias="containerType",
            description="The type of container that this edge points to. See `SourceIdentity.container_type`.",
        ),
    ] = None
    """
    The type of container that this edge points to. See `SourceIdentity.container_type`.
    """

    extended_data: typing_extensions.Annotated[
        typing.Optional[AppsPeopleOzExternalMergedpeopleapiEdgeKeyInfoExtensionData],
        FieldMetadata(alias="extendedData"),
        pydantic.Field(
            alias="extendedData", description="Data that is added to the proto by peopleapi read extensions."
        ),
    ] = None
    """
    Data that is added to the proto by peopleapi read extensions.
    """

    materialized: typing.Optional[bool] = pydantic.Field(default=None)
    """
    True indicates this edge links this source to a container represented by this person object. Note: Except for certain legacy clients, EdgeKeyInfo is only created for for edges to an entity in this person and this will always be true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
