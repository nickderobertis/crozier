

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.rescale_job_status_event import RescaleJobStatusEvent


class GetHtcProjectsProjectIdTasksTaskIdJobsJobIdEventsResponse(UniversalBaseModel):
    items: typing.Optional[typing.List[RescaleJobStatusEvent]] = None
    next: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
