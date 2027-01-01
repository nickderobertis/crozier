

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_anti_virus_recurring_weekly_weekly_action import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyAction,
)
from .update_schedule_update_schedule_anti_virus_recurring_weekly_weekly_day_of_week import (
    UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyDayOfWeek,
)


class UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeekly(UniversalBaseModel):
    day_of_week: typing.Optional[UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyDayOfWeek] = None
    at: typing.Optional[str] = None
    action: typing.Optional[UpdateScheduleUpdateScheduleAntiVirusRecurringWeeklyWeeklyAction] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
