

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_monthly_recurrence import SocialGraphApiProtoMonthlyRecurrence
from .social_graph_api_proto_yearly_recurrence_months_item import SocialGraphApiProtoYearlyRecurrenceMonthsItem


class SocialGraphApiProtoYearlyRecurrence(UniversalBaseModel):
    """
    Pattern for a YEARLY recurrence. A YEARLY recurrence is specified using a monthly pattern and a set of months the pattern applies to. Some examples: "Every January 16" : monthly_pattern { monthly_day_recurrence { month_day: 16 } } months: JANUARY "Fourth Thursday of November and December" : monthly_pattern { monthly_weekday_recurrence { week_day: THURSDAY week_day_number: 4 } } months: NOVEMBER months: DECEMBER Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService)
    """

    monthly_pattern: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoMonthlyRecurrence],
        FieldMetadata(alias="monthlyPattern"),
        pydantic.Field(alias="monthlyPattern", description="The monthly pattern to recur."),
    ] = None
    """
    The monthly pattern to recur.
    """

    months: typing.Optional[typing.List[SocialGraphApiProtoYearlyRecurrenceMonthsItem]] = pydantic.Field(default=None)
    """
    The months of the year to apply the pattern.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
