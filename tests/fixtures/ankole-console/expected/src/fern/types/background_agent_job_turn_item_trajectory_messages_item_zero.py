

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_item_trajectory_messages_item_zero_content import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroContent,
)
from .background_agent_job_turn_item_trajectory_messages_item_zero_role import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroRole,
)


class BackgroundAgentJobTurnItemTrajectoryMessagesItemZero(UniversalBaseModel):
    content: BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroContent
    id: typing.Optional[str] = None
    metadata: typing.Optional[typing.Dict[str, typing.Any]] = None
    role: BackgroundAgentJobTurnItemTrajectoryMessagesItemZeroRole

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
