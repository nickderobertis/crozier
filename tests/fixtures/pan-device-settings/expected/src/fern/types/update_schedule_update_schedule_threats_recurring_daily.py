

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_threats_recurring_daily_daily import (
    UpdateScheduleUpdateScheduleThreatsRecurringDailyDaily,
)


class UpdateScheduleUpdateScheduleThreatsRecurringDaily(UniversalBaseModel):
    daily: UpdateScheduleUpdateScheduleThreatsRecurringDailyDaily

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
