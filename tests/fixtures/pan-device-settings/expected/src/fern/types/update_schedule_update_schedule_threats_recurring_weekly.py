

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_threats_recurring_weekly_weekly import (
    UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeekly,
)


class UpdateScheduleUpdateScheduleThreatsRecurringWeekly(UniversalBaseModel):
    weekly: UpdateScheduleUpdateScheduleThreatsRecurringWeeklyWeekly

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
