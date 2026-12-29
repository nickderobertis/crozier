

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_progress_trials_item_result_agent_execution import TrialProgressTrialsItemResultAgentExecution
from .trial_progress_trials_item_result_exception_info import TrialProgressTrialsItemResultExceptionInfo
from .trial_progress_trials_item_result_step_results_item import TrialProgressTrialsItemResultStepResultsItem


class TrialProgressTrialsItemResult(UniversalBaseModel):
    trial_name: typing.Optional[str] = None
    task_name: typing.Optional[str] = None
    task_checksum: typing.Optional[str] = None
    started_at: typing.Optional[dt.datetime] = None
    finished_at: typing.Optional[dt.datetime] = None
    exception_info: typing.Optional[TrialProgressTrialsItemResultExceptionInfo] = None
    agent_execution: typing.Optional[TrialProgressTrialsItemResultAgentExecution] = None
    step_results: typing.Optional[typing.List[TrialProgressTrialsItemResultStepResultsItem]] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
