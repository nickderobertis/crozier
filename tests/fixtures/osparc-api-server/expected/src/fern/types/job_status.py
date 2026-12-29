

import datetime as dt
import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .error_dict import ErrorDict
from .job_id import JobId
from .percentage_int import PercentageInt
from .running_state import RunningState


class JobStatus(UniversalBaseModel):
    job_id: JobId
    state: RunningState
    progress: typing.Optional[PercentageInt] = None
    submitted_at: dt.datetime = pydantic.Field()
    """
    Last modification timestamp of the solver job
    """

    started_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp that indicate the moment the solver starts execution or None if the event did not occur
    """

    stopped_at: typing.Optional[dt.datetime] = pydantic.Field(default=None)
    """
    Timestamp at which the solver finished or killed execution or None if the event did not occur
    """

    errors: typing.Optional[typing.List[ErrorDict]] = pydantic.Field(default=None)
    """
    Error details when the job state is FAILED
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
