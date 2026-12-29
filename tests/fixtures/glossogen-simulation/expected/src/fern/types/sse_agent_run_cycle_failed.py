

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseAgentRunCycleFailed(UniversalBaseModel):
    """
    SSE event emitted when agent.run() raised an exception in the runner's retry loop.
    """

    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    cycle: int
    error_type: str
    message: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
