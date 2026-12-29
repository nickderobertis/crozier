

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SsellmResponseReceived(UniversalBaseModel):
    """
    SSE event emitted when the LLM returns a response (reasoning text).
    """

    event_id: str
    timestamp: dt.datetime
    agent_id: str
    text: typing.Optional[str] = None
    round_number: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
