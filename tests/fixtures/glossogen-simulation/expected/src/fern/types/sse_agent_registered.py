

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseAgentRegistered(UniversalBaseModel):
    """
    SSE event emitted when an agent joins the simulation.
    """

    event_id: str
    timestamp: dt.datetime
    agent_id: str
    role_name: str
    system_prompt: str
    channel_ids: typing.List[str]
    tool_names: typing.List[str]
    model: str
    provider: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
