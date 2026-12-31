

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_authentication import (
    PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication,
)
from .put_api_v2valetudo_config_interfaces_mqtt_request_connection_tls import (
    PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls,
)


class PutApiV2ValetudoConfigInterfacesMqttRequestConnection(UniversalBaseModel):
    host: str
    port: int
    tls: typing.Optional[PutApiV2ValetudoConfigInterfacesMqttRequestConnectionTls] = None
    authentication: typing.Optional[PutApiV2ValetudoConfigInterfacesMqttRequestConnectionAuthentication] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
