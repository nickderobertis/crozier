

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_wildfire_recurring_every15mins_every15mins_action import (
    UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction,
)


class UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15Mins(UniversalBaseModel):
    at: typing.Optional[int] = None
    action: typing.Optional[UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15MinsAction] = None
    sync_to_peer: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
