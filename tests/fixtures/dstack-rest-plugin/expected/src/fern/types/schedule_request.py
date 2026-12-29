

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .schedule_request_cron import ScheduleRequestCron


class ScheduleRequest(UniversalBaseModel):
    cron: ScheduleRequestCron = pydantic.Field()
    """
    A cron expression or a list of cron expressions specifying the UTC time when the run needs to be started
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
