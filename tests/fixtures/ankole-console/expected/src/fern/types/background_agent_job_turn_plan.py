

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_plan_step import BackgroundAgentJobTurnPlanStep


class BackgroundAgentJobTurnPlan(UniversalBaseModel):
    explanation: typing.Optional[str] = None
    steps: typing.List[BackgroundAgentJobTurnPlanStep]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
