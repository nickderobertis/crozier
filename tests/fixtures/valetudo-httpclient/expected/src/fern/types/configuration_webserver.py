

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .configuration_webserver_basic_auth import ConfigurationWebserverBasicAuth


class ConfigurationWebserver(UniversalBaseModel):
    port: float
    basic_auth: typing_extensions.Annotated[
        ConfigurationWebserverBasicAuth, FieldMetadata(alias="basicAuth"), pydantic.Field(alias="basicAuth")
    ]
    block_external_access: typing_extensions.Annotated[
        typing.Optional[bool], FieldMetadata(alias="blockExternalAccess"), pydantic.Field(alias="blockExternalAccess")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
