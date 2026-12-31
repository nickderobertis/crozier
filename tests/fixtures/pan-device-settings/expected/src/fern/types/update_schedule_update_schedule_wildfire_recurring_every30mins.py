

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_schedule_update_schedule_wildfire_recurring_every30mins_every30mins import (
    UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30Mins,
)


class UpdateScheduleUpdateScheduleWildfireRecurringEvery30Mins(UniversalBaseModel):
    every30mins: typing_extensions.Annotated[
        UpdateScheduleUpdateScheduleWildfireRecurringEvery30MinsEvery30Mins,
        FieldMetadata(alias="every_30_mins"),
        pydantic.Field(alias="every_30_mins"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
