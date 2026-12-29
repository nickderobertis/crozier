

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata


class FederationOutgoing(UniversalBaseModel):
    display_name: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="displayName"), pydantic.Field(alias="displayName")
    ] = None
    address: typing.Optional[str] = None
    port: typing.Optional[int] = None
    enabled: typing.Optional[bool] = None
    protocol_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="protocolVersion"), pydantic.Field(alias="protocolVersion")
    ] = None
    reconnect_interval: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="reconnectInterval"), pydantic.Field(alias="reconnectInterval")
    ] = None
    filter: typing.Optional[str] = None
    max_frame_size: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxFrameSize"), pydantic.Field(alias="maxFrameSize")
    ] = None
    fallback: typing.Optional[str] = None
    max_retries: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxRetries"), pydantic.Field(alias="maxRetries")
    ] = None
    unlimited_retries: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="unlimitedRetries"), pydantic.Field(alias="unlimitedRetries")
    ] = None
    connection_token: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="connectionToken"), pydantic.Field(alias="connectionToken")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
