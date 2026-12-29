

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentSwapEventDto(UniversalBaseModel):
    """
    One in-run agent swap, surfaced for per-instance tab rendering on the FE.

    Each ``AgentSwappedMidRun`` event in the run's JSONL becomes one DTO.
    The FE groups consecutive events by ``agent_id`` to derive an ordered
    list of agent instances (generations) and split message visibility
    by round range.
    """

    agent_id: str
    round_number: int
    timestamp: dt.datetime
    new_model: str
    new_provider: str
    system_prompt: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
