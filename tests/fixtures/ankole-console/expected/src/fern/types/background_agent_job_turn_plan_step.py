

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_plan_step_status import BackgroundAgentJobTurnPlanStepStatus


class BackgroundAgentJobTurnPlanStep(UniversalBaseModel):
    status: BackgroundAgentJobTurnPlanStepStatus
    step: str

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
