

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .mqtt_config_dto_interfaces_homeassistant import MqttConfigDtoInterfacesHomeassistant
from .mqtt_config_dto_interfaces_homie import MqttConfigDtoInterfacesHomie


class MqttConfigDtoInterfaces(UniversalBaseModel):
    homie: MqttConfigDtoInterfacesHomie
    homeassistant: MqttConfigDtoInterfacesHomeassistant

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
