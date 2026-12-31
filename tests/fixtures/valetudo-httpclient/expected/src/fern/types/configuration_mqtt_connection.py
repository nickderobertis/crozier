

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .configuration_mqtt_connection_authentication import ConfigurationMqttConnectionAuthentication
from .configuration_mqtt_connection_tls import ConfigurationMqttConnectionTls


class ConfigurationMqttConnection(UniversalBaseModel):
    host: str
    port: int
    tls: typing.Optional[ConfigurationMqttConnectionTls] = None
    authentication: typing.Optional[ConfigurationMqttConnectionAuthentication] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
