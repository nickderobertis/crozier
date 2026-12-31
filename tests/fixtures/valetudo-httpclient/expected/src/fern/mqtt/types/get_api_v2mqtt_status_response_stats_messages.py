

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .get_api_v2mqtt_status_response_stats_messages_bytes import GetApiV2MqttStatusResponseStatsMessagesBytes
from .get_api_v2mqtt_status_response_stats_messages_count import GetApiV2MqttStatusResponseStatsMessagesCount


class GetApiV2MqttStatusResponseStatsMessages(UniversalBaseModel):
    count: typing.Optional[GetApiV2MqttStatusResponseStatsMessagesCount] = None
    bytes: typing.Optional[GetApiV2MqttStatusResponseStatsMessagesBytes] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
