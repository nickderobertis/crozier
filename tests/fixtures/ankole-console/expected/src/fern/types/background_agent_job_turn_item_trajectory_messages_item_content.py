

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_item_trajectory_messages_item_content_role import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemContentRole,
)


class BackgroundAgentJobTurnItemTrajectoryMessagesItemContent(UniversalBaseModel):
    content: str
    id: typing.Optional[str] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    name: str
    namespace: typing.Optional[str] = None
    role: BackgroundAgentJobTurnItemTrajectoryMessagesItemContentRole
    tool_call_id: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
