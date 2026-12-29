

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .run_status import RunStatus


class SseSimulationEnded(UniversalBaseModel):
    """
    SSE event emitted once when the simulation finishes.
    """

    event_id: str
    timestamp: dt.datetime
    reason: RunStatus
    total_messages: int
    total_cost_usd: float
    duration_seconds: float

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
