

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_progress_lock_trials_item_task import TrialProgressLockTrialsItemTask


class TrialProgressLockTrialsItem(UniversalBaseModel):
    task: TrialProgressLockTrialsItemTask

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
