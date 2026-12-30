

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .mqtt_config_dto_connection_authentication_client_certificate import (
    MqttConfigDtoConnectionAuthenticationClientCertificate,
)
from .mqtt_config_dto_connection_authentication_credentials import MqttConfigDtoConnectionAuthenticationCredentials


class MqttConfigDtoConnectionAuthentication(UniversalBaseModel):
    credentials: typing.Optional[MqttConfigDtoConnectionAuthenticationCredentials] = None
    client_certificate: typing_extensions.Annotated[
        typing.Optional[MqttConfigDtoConnectionAuthenticationClientCertificate],
        FieldMetadata(alias="clientCertificate"),
        pydantic.Field(alias="clientCertificate"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
