

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2mqtt_properties_response_defaults_customizations import (
    GetApiV2MqttPropertiesResponseDefaultsCustomizations,
)
from .get_api_v2mqtt_properties_response_defaults_identity import GetApiV2MqttPropertiesResponseDefaultsIdentity


class GetApiV2MqttPropertiesResponseDefaults(UniversalBaseModel):
    identity: typing.Optional[GetApiV2MqttPropertiesResponseDefaultsIdentity] = None
    customizations: typing.Optional[GetApiV2MqttPropertiesResponseDefaultsCustomizations] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
