

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .update_schedule_update_schedule_wildfire_recurring_every15mins_every15mins import (
    UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15Mins,
)


class UpdateScheduleUpdateScheduleWildfireRecurringEvery15Mins(UniversalBaseModel):
    every15mins: typing_extensions.Annotated[
        UpdateScheduleUpdateScheduleWildfireRecurringEvery15MinsEvery15Mins,
        FieldMetadata(alias="every_15_mins"),
        pydantic.Field(alias="every_15_mins"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
