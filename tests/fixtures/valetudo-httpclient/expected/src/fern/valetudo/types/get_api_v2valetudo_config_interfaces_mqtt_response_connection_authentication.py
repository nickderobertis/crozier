

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication_client_certificate import (
    GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication_credentials import (
    GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials,
)


class GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication(UniversalBaseModel):
    credentials: typing.Optional[GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationCredentials] = None
    client_certificate: typing_extensions.Annotated[
        typing.Optional[GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthenticationClientCertificate],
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
