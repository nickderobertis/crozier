

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_active_item import BackgroundAgentJobTurnActiveItem
from .background_agent_job_turn_plan import BackgroundAgentJobTurnPlan
from .background_agent_job_turn_tool_execution_mechanism import BackgroundAgentJobTurnToolExecutionMechanism
from .background_agent_job_turn_tool_usage import BackgroundAgentJobTurnToolUsage


class BackgroundAgentJobTurnProgress(UniversalBaseModel):
    active_item: typing.Optional[BackgroundAgentJobTurnActiveItem] = None
    completed_items: int
    files_changed: typing.List[str]
    plan: typing.Optional[BackgroundAgentJobTurnPlan] = None
    tool_calls: int
    tool_execution_mechanisms: typing.Optional[typing.List[BackgroundAgentJobTurnToolExecutionMechanism]] = None
    tools_used: typing.List[BackgroundAgentJobTurnToolUsage]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
