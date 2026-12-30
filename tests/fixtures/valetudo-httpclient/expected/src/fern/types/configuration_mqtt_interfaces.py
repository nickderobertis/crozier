

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .configuration_mqtt_interfaces_homeassistant import ConfigurationMqttInterfacesHomeassistant
from .configuration_mqtt_interfaces_homie import ConfigurationMqttInterfacesHomie


class ConfigurationMqttInterfaces(UniversalBaseModel):
    homie: ConfigurationMqttInterfacesHomie
    homeassistant: ConfigurationMqttInterfacesHomeassistant

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
