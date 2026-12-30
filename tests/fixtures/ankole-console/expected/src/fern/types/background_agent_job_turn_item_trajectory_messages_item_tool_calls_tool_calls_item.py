

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_item_trajectory_messages_item_tool_calls_tool_calls_item_function import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItemFunction,
)
from .background_agent_job_turn_item_trajectory_messages_item_tool_calls_tool_calls_item_type import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItemType,
)


class BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItem(UniversalBaseModel):
    function: BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItemFunction
    id: str
    type: BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCallsToolCallsItemType

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
