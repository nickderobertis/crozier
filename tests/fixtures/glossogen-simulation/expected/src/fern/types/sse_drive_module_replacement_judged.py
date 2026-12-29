

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class SseDriveModuleReplacementJudged(UniversalBaseModel):
    """
    SSE event carrying the replacement judge's verdict for a service_component call.

    Mirrors the persisted :class:`DriveModuleReplacementJudged` field names,
    since the live stream emits the raw event dict under its ``event_type``.
    """

    event_id: str
    timestamp: dt.datetime
    agent_id: str
    round_number: int
    step_index: int
    expected_action: str
    technician_action: str
    judge_match: bool
    judge_explanation: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
