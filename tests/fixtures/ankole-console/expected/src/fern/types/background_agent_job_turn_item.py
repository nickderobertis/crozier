

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_item_kind import BackgroundAgentJobTurnItemKind
from .background_agent_job_turn_item_status import BackgroundAgentJobTurnItemStatus
from .background_agent_job_turn_item_trajectory import BackgroundAgentJobTurnItemTrajectory
from .background_agent_job_turn_progress import BackgroundAgentJobTurnProgress
from .background_agent_job_turn_usage import BackgroundAgentJobTurnUsage


class BackgroundAgentJobTurnItem(UniversalBaseModel):
    attempt: int
    completed_at: typing.Optional[str] = None
    error: typing.Dict[str, typing.Any]
    id: str
    inserted_at: str
    kind: BackgroundAgentJobTurnItemKind
    progress: BackgroundAgentJobTurnProgress
    revision: int
    runtime_thread_id: str
    runtime_turn_id: str
    started_at: str
    status: BackgroundAgentJobTurnItemStatus
    trajectory: BackgroundAgentJobTurnItemTrajectory
    updated_at: str
    usage: typing.Optional[BackgroundAgentJobTurnUsage] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
