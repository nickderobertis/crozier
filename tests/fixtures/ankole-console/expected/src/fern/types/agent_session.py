

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .agent_session_kind import AgentSessionKind


class AgentSession(UniversalBaseModel):
    """
    One actor session surfaced from durable schedule, event, or job rows.
    """

    kind: AgentSessionKind = pydantic.Field()
    """
    `job` marks a background-agent-job session (id `"job:<id>"`).
    """

    last_activity_at: typing.Optional[str] = None
    session_id: str
    status: typing.Optional[str] = None
    title: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
