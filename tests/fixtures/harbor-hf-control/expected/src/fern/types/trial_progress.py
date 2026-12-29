

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_progress_jobs_item import TrialProgressJobsItem
from .trial_progress_lock import TrialProgressLock
from .trial_progress_trials_item import TrialProgressTrialsItem


class TrialProgress(UniversalBaseModel):
    observed_at: dt.datetime
    jobs_observed_at: typing.Optional[dt.datetime] = None
    lock: typing.Optional[TrialProgressLock] = None
    trials: typing.List[TrialProgressTrialsItem]
    jobs: typing.List[TrialProgressJobsItem]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
