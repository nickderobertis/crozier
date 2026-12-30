

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_authentication import (
    GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_connection_tls import (
    GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls,
)


class GetApiV2ValetudoConfigInterfacesMqttResponseConnection(UniversalBaseModel):
    host: str
    port: int
    tls: typing.Optional[GetApiV2ValetudoConfigInterfacesMqttResponseConnectionTls] = None
    authentication: typing.Optional[GetApiV2ValetudoConfigInterfacesMqttResponseConnectionAuthentication] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
