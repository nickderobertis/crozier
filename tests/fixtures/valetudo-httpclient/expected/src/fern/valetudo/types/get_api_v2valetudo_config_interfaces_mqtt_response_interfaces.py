

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2valetudo_config_interfaces_mqtt_response_interfaces_homeassistant import (
    GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant,
)
from .get_api_v2valetudo_config_interfaces_mqtt_response_interfaces_homie import (
    GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie,
)


class GetApiV2ValetudoConfigInterfacesMqttResponseInterfaces(UniversalBaseModel):
    homie: GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomie
    homeassistant: GetApiV2ValetudoConfigInterfacesMqttResponseInterfacesHomeassistant

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
