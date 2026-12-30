

import typing

import pydantic
import typing_extensions
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...core.serialization import FieldMetadata
from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication_client_certificate import (
    PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate,
)
from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication_credentials import (
    PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials,
)


class PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication(UniversalBaseModel):
    credentials: typing.Optional[PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationCredentials] = None
    client_certificate: typing_extensions.Annotated[
        typing.Optional[PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthenticationClientCertificate],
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
