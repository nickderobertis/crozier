

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseInjectionDelivered(UniversalBaseModel):
    """
    SSE event emitted when a scenario injection is pushed to an agent.
    """

    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    injection_text: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
