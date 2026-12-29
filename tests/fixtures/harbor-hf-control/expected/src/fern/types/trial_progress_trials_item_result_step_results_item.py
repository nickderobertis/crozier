

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_progress_trials_item_result_step_results_item_agent_execution import (
    TrialProgressTrialsItemResultStepResultsItemAgentExecution,
)


class TrialProgressTrialsItemResultStepResultsItem(UniversalBaseModel):
    agent_execution: typing.Optional[TrialProgressTrialsItemResultStepResultsItemAgentExecution] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
