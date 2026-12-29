

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .federation_port import FederationPort
from .tls import Tls
from .v1tls import V1Tls


class FederationServer(UniversalBaseModel):
    tls: Tls
    federation_port: typing_extensions.Annotated[
        typing.Optional[typing.List[FederationPort]],
        FieldMetadata(alias="federationPort"),
        pydantic.Field(alias="federationPort"),
    ] = None
    v1tls: typing_extensions.Annotated[
        typing.Optional[typing.List[V1Tls]], FieldMetadata(alias="v1Tls"), pydantic.Field(alias="v1Tls")
    ] = None
    port: typing.Optional[int] = None
    core_version: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="coreVersion"), pydantic.Field(alias="coreVersion")
    ] = None
    v1enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="v1Enabled"), pydantic.Field(alias="v1Enabled")
    ] = None
    v2port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="v2Port"), pydantic.Field(alias="v2Port")
    ] = None
    v2enabled: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="v2Enabled"), pydantic.Field(alias="v2Enabled")
    ] = None
    web_base_url: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="webBaseUrl"), pydantic.Field(alias="webBaseUrl")
    ] = None
    https_port: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="httpsPort"), pydantic.Field(alias="httpsPort")
    ] = None
    health_check_interval_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="healthCheckIntervalSeconds"),
        pydantic.Field(alias="healthCheckIntervalSeconds"),
    ] = None
    initialization_delay_seconds: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="initializationDelaySeconds"),
        pydantic.Field(alias="initializationDelaySeconds"),
    ] = None
    max_message_size_bytes: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="maxMessageSizeBytes"), pydantic.Field(alias="maxMessageSizeBytes")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
