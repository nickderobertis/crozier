

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mqtt_config_dto_connection_authentication import MqttConfigDtoConnectionAuthentication
from .mqtt_config_dto_connection_tls import MqttConfigDtoConnectionTls


class MqttConfigDtoConnection(UniversalBaseModel):
    host: str
    port: int
    tls: typing.Optional[MqttConfigDtoConnectionTls] = None
    authentication: typing.Optional[MqttConfigDtoConnectionAuthentication] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
