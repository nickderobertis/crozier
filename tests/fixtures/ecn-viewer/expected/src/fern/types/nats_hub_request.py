

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class NatsHubRequest(UniversalBaseModel):
    host: str
    server_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="serverPort"), pydantic.Field(alias="serverPort")
    ] = None
    cluster_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="clusterPort"), pydantic.Field(alias="clusterPort")
    ] = None
    leaf_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="leafPort"), pydantic.Field(alias="leafPort")
    ] = None
    mqtt_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="mqttPort"), pydantic.Field(alias="mqttPort")
    ] = None
    http_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="httpPort"), pydantic.Field(alias="httpPort")
    ] = None
    js_storage_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsStorageSize"),
        pydantic.Field(
            alias="jsStorageSize", description="JetStream max file store (e.g. 10g, 1t). Units m, mb, g, gb, t, tb."
        ),
    ] = None
    """
    JetStream max file store (e.g. 10g, 1t). Units m, mb, g, gb, t, tb.
    """

    js_memory_store_size: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="jsMemoryStoreSize"),
        pydantic.Field(
            alias="jsMemoryStoreSize", description="JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb."
        ),
    ] = None
    """
    JetStream max memory store (e.g. 1g). Units m, mb, g, gb, t, tb.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
