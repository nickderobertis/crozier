

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .google_assistant_embedded_v1alarm_recurrence_day_of_week_item import (
    GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem,
)


class GoogleAssistantEmbeddedV1AlarmRecurrence(UniversalBaseModel):
    """
    A description of the dates when an alarm should recur.
    """

    day_of_week: typing_extensions.Annotated[
        typing.Optional[typing.List[GoogleAssistantEmbeddedV1AlarmRecurrenceDayOfWeekItem]],
        FieldMetadata(alias="dayOfWeek"),
        pydantic.Field(
            alias="dayOfWeek",
            description="Specifies a weekly or daily recurrence. Constraint: The date falls on one of these days of the week, in 0...6 (Sunday...Saturday). Should not be empty.",
        ),
    ] = None
    """
    Specifies a weekly or daily recurrence. Constraint: The date falls on one of these days of the week, in 0...6 (Sunday...Saturday). Should not be empty.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
