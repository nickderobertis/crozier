

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_wildfire_recurring_every_hour_every_hour_action import (
    UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHourAction,
)


class UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHour(UniversalBaseModel):
    at: typing.Optional[int] = None
    action: typing.Optional[UpdateScheduleUpdateScheduleWildfireRecurringEveryHourEveryHourAction] = None
    sync_to_peer: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
