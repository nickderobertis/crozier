

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .put_api_v2valetudo_config_interfaces_mqtt_request_interfaces_homeassistant import (
    PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant,
)
from .put_api_v2valetudo_config_interfaces_mqtt_request_interfaces_homie import (
    PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie,
)


class PutApiV2ValetudoConfigInterfacesMqttRequestInterfaces(UniversalBaseModel):
    homie: PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomie
    homeassistant: PutApiV2ValetudoConfigInterfacesMqttRequestInterfacesHomeassistant

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
