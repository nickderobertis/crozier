

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_item_trajectory_messages_item_tool_calls_role import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsRole,
)
from .background_agent_job_turn_item_trajectory_messages_item_tool_calls_tool_calls_item import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItem,
)


class BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCalls(UniversalBaseModel):
    content: str
    id: typing.Optional[str] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    role: BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsRole
    tool_calls: typing.Optional[typing.List[BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItem]] = (
        None
    )

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
