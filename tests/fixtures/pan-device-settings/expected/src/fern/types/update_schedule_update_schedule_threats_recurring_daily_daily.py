

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_threats_recurring_daily_daily_action import (
    UpdateScheduleUpdateScheduleThreatsRecurringDailyDailyAction,
)


class UpdateScheduleUpdateScheduleThreatsRecurringDailyDaily(UniversalBaseModel):
    at: str
    action: typing.Optional[UpdateScheduleUpdateScheduleThreatsRecurringDailyDailyAction] = None
    disable_new_content: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
