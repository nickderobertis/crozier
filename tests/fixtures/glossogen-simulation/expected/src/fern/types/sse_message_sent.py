

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .sse_simulation_message_payload import SseSimulationMessagePayload


class SseMessageSent(UniversalBaseModel):
    """
    SSE event emitted when an agent sends a message to a channel.
    """

    event_id: str
    timestamp: dt.datetime
    message: SseSimulationMessagePayload
    round_number: int
    token_count: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
