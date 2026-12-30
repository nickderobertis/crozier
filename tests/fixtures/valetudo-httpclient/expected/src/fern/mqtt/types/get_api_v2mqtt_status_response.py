

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2mqtt_status_response_state import GetApiV2MqttStatusResponseState
from .get_api_v2mqtt_status_response_stats import GetApiV2MqttStatusResponseStats


class GetApiV2MqttStatusResponse(UniversalBaseModel):
    state: typing.Optional[GetApiV2MqttStatusResponseState] = None
    stats: typing.Optional[GetApiV2MqttStatusResponseStats] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
