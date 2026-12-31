

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class GetApiV2MqttStatusResponseStatsConnection(UniversalBaseModel):
    connects: typing.Optional[float] = None
    disconnects: typing.Optional[float] = None
    reconnects: typing.Optional[float] = None
    errors: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
