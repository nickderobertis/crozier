

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseSimulationStarted(UniversalBaseModel):
    """
    SSE event emitted once when a simulation begins.
    """

    event_id: str
    run_id: str
    timestamp: dt.datetime
    scenario_name: str
    scenario_description: str
    channel_ids: typing.List[str]
    scenario_config: typing.Dict[str, typing.Any]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
