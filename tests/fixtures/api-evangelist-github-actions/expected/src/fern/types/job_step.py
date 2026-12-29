

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .job_step_conclusion import JobStepConclusion
from .job_step_status import JobStepStatus


class JobStep(UniversalBaseModel):
    name: typing.Optional[str] = None
    status: typing.Optional[JobStepStatus] = None
    conclusion: typing.Optional[JobStepConclusion] = None
    number: typing.Optional[int] = None
    started_at: typing.Optional[dt.datetime] = None
    completed_at: typing.Optional[dt.datetime] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
