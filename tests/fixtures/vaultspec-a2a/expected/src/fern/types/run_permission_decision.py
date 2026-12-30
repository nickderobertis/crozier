

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel


class RunPermissionDecision(UniversalBaseModel):
    """
    One permission decision this run settled, as the audit log recorded it.

    Answers which tool call was approved or refused, with which option, and when.
    Carries no tool INPUT and no prompt text, so a caller reviewing what a run was
    permitted to do never has to read what it was asked to do.

    ``agent_id`` is nullable because it is genuinely not knowable at the decision
    seam rather than merely unset: the interrupt payload carries the tool, its
    input, and the options, but no agent. An unattributed decision is still a real
    record, and the alternative is fabricating attribution.
    """

    tool_name: str
    action: str
    option_id: typing.Optional[str] = None
    agent_id: typing.Optional[str] = None
    responded_at: dt.datetime

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
