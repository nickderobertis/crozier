

import typing

from .background_agent_job_turn_item_trajectory_messages_item_content import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemContent,
)
from .background_agent_job_turn_item_trajectory_messages_item_tool_calls import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCalls,
)
from .background_agent_job_turn_item_trajectory_messages_item_zero import (
    BackgroundAgentJobTurnItemTrajectoryMessagesItemZero,
)

BackgroundAgentJobTurnItemTrajectoryMessagesItem = typing.Union[
    BackgroundAgentJobTurnItemTrajectoryMessagesItemZero,
    BackgroundAgentJobTurnItemTrajectoryMessagesItemToolCalls,
    BackgroundAgentJobTurnItemTrajectoryMessagesItemContent,
]
