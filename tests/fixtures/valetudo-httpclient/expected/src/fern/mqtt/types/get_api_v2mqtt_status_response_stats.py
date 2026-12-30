

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2mqtt_status_response_stats_connection import GetApiV2MqttStatusResponseStatsConnection
from .get_api_v2mqtt_status_response_stats_messages import GetApiV2MqttStatusResponseStatsMessages


class GetApiV2MqttStatusResponseStats(UniversalBaseModel):
    messages: typing.Optional[GetApiV2MqttStatusResponseStatsMessages] = None
    connection: typing.Optional[GetApiV2MqttStatusResponseStatsConnection] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
