

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_weekly_recurrence_week_day_item import SocialGraphApiProtoWeeklyRecurrenceWeekDayItem


class SocialGraphApiProtoWeeklyRecurrence(UniversalBaseModel):
    """
    Pattern for a WEEKLY recurrence. You must specify at least one week_day. Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService)
    """

    week_day: typing_extensions.Annotated[
        typing.Optional[typing.List[SocialGraphApiProtoWeeklyRecurrenceWeekDayItem]],
        FieldMetadata(alias="weekDay"),
        pydantic.Field(alias="weekDay", description="Set of weekdays the recurrence applies to."),
    ] = None
    """
    Set of weekdays the recurrence applies to.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
