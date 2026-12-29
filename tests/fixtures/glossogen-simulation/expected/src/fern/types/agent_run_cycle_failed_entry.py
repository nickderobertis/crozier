

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class AgentRunCycleFailedEntry(UniversalBaseModel):
    """
    A single agent-run-cycle failure extracted from the event log.

    One entry per ``AgentRunCycleFailed`` event. ``error_type`` is the
    exception class name (e.g. ``"ContentFilterError"``).
    """

    message_id: str
    agent_id: str
    timestamp: dt.datetime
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
