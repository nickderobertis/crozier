

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_progress_trials_item_config import TrialProgressTrialsItemConfig
from .trial_progress_trials_item_lock import TrialProgressTrialsItemLock
from .trial_progress_trials_item_result import TrialProgressTrialsItemResult


class TrialProgressTrialsItem(UniversalBaseModel):
    observed_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    When this trial's artifact identity was last checked. Retained completed records keep their previous check time.
    """

    trial_name: str
    config: typing.Optional[TrialProgressTrialsItemConfig] = None
    lock: typing.Optional[TrialProgressTrialsItemLock] = None
    result: typing.Optional[TrialProgressTrialsItemResult] = None
    reward: typing.Optional[float] = None
    cost_usd: typing.Optional[float] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
