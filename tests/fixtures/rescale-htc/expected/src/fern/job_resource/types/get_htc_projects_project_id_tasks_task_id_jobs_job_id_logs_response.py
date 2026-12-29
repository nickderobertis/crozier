

import typing

import pydantic
from ...core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ...types.htc_log_event import HtcLogEvent


class GetHtcProjectsProjectIdTasksTaskIdJobsJobIdLogsResponse(UniversalBaseModel):
    items: typing.Optional[typing.List[HtcLogEvent]] = None
    next: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
