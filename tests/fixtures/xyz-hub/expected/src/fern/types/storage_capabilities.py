

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class StorageCapabilities(UniversalBaseModel):
    """
    Arbitrary parameters to be provided to the remote function with the event.
    """

    preserialized_response_support: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="preserializedResponseSupport"),
        pydantic.Field(alias="preserializedResponseSupport", description="If the lambda supports pre-serialization."),
    ] = None
    """
    If the lambda supports pre-serialization.
    """

    relocation_support: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="relocationSupport"),
        pydantic.Field(alias="relocationSupport", description="If the lambda supports relocation events."),
    ] = None
    """
    If the lambda supports relocation events.
    """

    max_uncompressed_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxUncompressedSize"),
        pydantic.Field(
            alias="maxUncompressedSize",
            description="The maximum size of the payload, which the connector accepts as uncompressed data.",
        ),
    ] = None
    """
    The maximum size of the payload, which the connector accepts as uncompressed data.
    """

    max_payload_size: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="maxPayloadSize"),
        pydantic.Field(
            alias="maxPayloadSize",
            description="The maximum size of the event, which this connector can directly receive.",
        ),
    ] = None
    """
    The maximum size of the event, which this connector can directly receive.
    """

    property_search: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="propertySearch"),
        pydantic.Field(
            alias="propertySearch",
            description="Whether searching by properties is supported. (Only applicable for storage connectors)",
        ),
    ] = None
    """
    Whether searching by properties is supported. (Only applicable for storage connectors)
    """

    searchable_properties_configuration: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="searchablePropertiesConfiguration"),
        pydantic.Field(
            alias="searchablePropertiesConfiguration",
            description="Whether it's supported to configure the searchableProperties of spaces. (Only applicable for storage connectors)",
        ),
    ] = None
    """
    Whether it's supported to configure the searchableProperties of spaces. (Only applicable for storage connectors)
    """

    enable_auto_cache: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="enableAutoCache"),
        pydantic.Field(
            alias="enableAutoCache", description="Whether automatic caching configuration for spaces is supported."
        ),
    ] = None
    """
    Whether automatic caching configuration for spaces is supported.
    """

    clustering_types: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="clusteringTypes"),
        pydantic.Field(
            alias="clusteringTypes",
            description='A list of supported clustering types / algorithms. ("hexbin", "quad", "quadbin") (Only applicable for storage connectors)',
        ),
    ] = None
    """
    A list of supported clustering types / algorithms. ("hexbin", "quad", "quadbin") (Only applicable for storage connectors)
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
