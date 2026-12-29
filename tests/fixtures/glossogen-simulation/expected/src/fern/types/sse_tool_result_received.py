

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseToolResultReceived(UniversalBaseModel):
    """
    SSE event emitted when a tool call completes and returns a result.
    """

    event_id: str
    timestamp: dt.datetime
    agent_id: str
    tool_name: str
    call_id: str
    arguments: typing.Dict[str, typing.Any]
    result: str
    round_number: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
