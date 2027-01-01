

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_anti_virus_recurring_hourly_hourly_action import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourlyAction,
)


class UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourly(UniversalBaseModel):
    at: int
    action: typing.Optional[UpdateScheduleUpdateScheduleAntiVirusRecurringHourlyHourlyAction] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
