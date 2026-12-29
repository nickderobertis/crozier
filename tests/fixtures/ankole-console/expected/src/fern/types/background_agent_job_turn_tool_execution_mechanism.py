

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .background_agent_job_turn_tool_execution_mechanism_execution_mechanism import (
    BackgroundAgentJobTurnToolExecutionMechanismExecutionMechanism,
)


class BackgroundAgentJobTurnToolExecutionMechanism(UniversalBaseModel):
    calls: int
    execution_mechanism: BackgroundAgentJobTurnToolExecutionMechanismExecutionMechanism
    name: str
    namespace: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
