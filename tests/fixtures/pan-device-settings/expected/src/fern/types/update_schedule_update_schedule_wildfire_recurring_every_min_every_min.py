

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .update_schedule_update_schedule_wildfire_recurring_every_min_every_min_action import (
    UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMinAction,
)


class UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMin(UniversalBaseModel):
    action: typing.Optional[UpdateScheduleUpdateScheduleWildfireRecurringEveryMinEveryMinAction] = None
    sync_to_peer: typing.Optional[bool] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
