

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .trial_progress_jobs_item_role import TrialProgressJobsItemRole
from .trial_progress_jobs_item_stage import TrialProgressJobsItemStage


class TrialProgressJobsItem(UniversalBaseModel):
    id: str
    run_id: str
    role: TrialProgressJobsItemRole
    stage: TrialProgressJobsItemStage
    created_at: dt.datetime
    started_at: typing.Optional[dt.datetime] = None
    finished_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
