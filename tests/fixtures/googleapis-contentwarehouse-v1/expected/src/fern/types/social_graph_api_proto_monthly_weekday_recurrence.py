

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_monthly_weekday_recurrence_week_day import (
    SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay,
)


class SocialGraphApiProtoMonthlyWeekdayRecurrence(UniversalBaseModel):
    """
    Pattern for a MONTHLY recurrence. This Monthly reccurence supports: 1. The nth specific weekday of the month. For example, the 3rd Wednesday of the month. This represents the 3rd instance of a Wednesday of the month, regardless of what weekday the month started on. It does not necessarily mean the Wednesday on the 3rd week of the month. Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService)
    """

    week_day: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoMonthlyWeekdayRecurrenceWeekDay],
        FieldMetadata(alias="weekDay"),
        pydantic.Field(
            alias="weekDay",
            description="The nth occurrence of week_day to match. I.e. For 3rd Wednesday of the month, week_day = WEDNESDAY and week_day_number = 3. Values beyond the end of the month are skipped.",
        ),
    ] = None
    """
    The nth occurrence of week_day to match. I.e. For 3rd Wednesday of the month, week_day = WEDNESDAY and week_day_number = 3. Values beyond the end of the month are skipped.
    """

    week_day_number: typing_extensions.Annotated[
        typing.Optional[int], FieldMetadata(alias="weekDayNumber"), pydantic.Field(alias="weekDayNumber")
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
