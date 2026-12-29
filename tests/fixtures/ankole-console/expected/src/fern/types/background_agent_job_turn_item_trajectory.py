

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_item_trajectory_format import BackgroundAgentJobTurnItemTrajectoryFormat
from .background_agent_job_turn_item_trajectory_messages_item import BackgroundAgentJobTurnItemTrajectoryMessagesItem
from .background_agent_job_turn_item_trajectory_metadata import BackgroundAgentJobTurnItemTrajectoryMetadata


class BackgroundAgentJobTurnItemTrajectory(UniversalBaseModel):
    format: BackgroundAgentJobTurnItemTrajectoryFormat
    messages: typing.List[BackgroundAgentJobTurnItemTrajectoryMessagesItem]
    metadata: typing.Optional[BackgroundAgentJobTurnItemTrajectoryMetadata] = None
    version: int

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
