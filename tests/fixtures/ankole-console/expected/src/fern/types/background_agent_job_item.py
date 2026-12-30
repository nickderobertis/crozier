

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_item_status import BackgroundAgentJobItemStatus
from .background_agent_job_turn_item import BackgroundAgentJobTurnItem


class BackgroundAgentJobItem(UniversalBaseModel):
    agent_uid: str
    attempts: int
    completed_at: typing.Optional[str] = None
    duration_seconds: int
    error: typing.Dict[str, typing.Any]
    execution_failures: int
    id: int
    inserted_at: str
    metadata: typing.Dict[str, typing.Any]
    model_profile: str
    owner_session_id: str
    queued_at: typing.Optional[str] = None
    reply_route: typing.Dict[str, typing.Any]
    result: typing.Dict[str, typing.Any]
    runtime_thread_id: typing.Optional[str] = None
    source_actor_event_id: typing.Optional[str] = None
    source_tool_call_id: str
    started_at: typing.Optional[str] = None
    status: BackgroundAgentJobItemStatus
    task: str
    title: str
    turns: typing.Optional[typing.List[BackgroundAgentJobTurnItem]] = pydantic.Field(default=None)
    """
    One bounded page of runtime Turns, newest Turns first, in chronological order.
    """

    turns_next_cursor: typing.Optional[str] = pydantic.Field(default=None)
    """
    Opaque cursor for the page of older Turns; null on the last page.
    """

    updated_at: str
    workspace_template_id: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
