

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseRoundAdvanced(UniversalBaseModel):
    """
    SSE event emitted when the game clock advances to a new round.
    """

    event_id: str
    timestamp: dt.datetime
    round_number: int
    trigger: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
