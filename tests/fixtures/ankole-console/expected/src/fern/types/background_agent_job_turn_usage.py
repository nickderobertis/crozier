

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_usage_breakdown import BackgroundAgentJobTurnUsageBreakdown


class BackgroundAgentJobTurnUsage(UniversalBaseModel):
    last_model_call: BackgroundAgentJobTurnUsageBreakdown
    model_context_window: typing.Optional[int] = None
    thread_total: BackgroundAgentJobTurnUsageBreakdown

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
