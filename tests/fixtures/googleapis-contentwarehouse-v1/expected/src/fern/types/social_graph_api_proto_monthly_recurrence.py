

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .social_graph_api_proto_monthly_day_recurrence import SocialGraphApiProtoMonthlyDayRecurrence
from .social_graph_api_proto_monthly_weekday_recurrence import SocialGraphApiProtoMonthlyWeekdayRecurrence


class SocialGraphApiProtoMonthlyRecurrence(UniversalBaseModel):
    """
    A MONTHLY recurrence can be one of a MonthlyDayRecurrence or MonthlyWeekdayRecurrence but not both. Used in PeopleAPI layers + FBS/ContactsService (not in ProfileService)
    """

    monthly_day_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoMonthlyDayRecurrence],
        FieldMetadata(alias="monthlyDayRecurrence"),
        pydantic.Field(alias="monthlyDayRecurrence"),
    ] = None
    monthly_weekday_recurrence: typing_extensions.Annotated[
        typing.Optional[SocialGraphApiProtoMonthlyWeekdayRecurrence],
        FieldMetadata(alias="monthlyWeekdayRecurrence"),
        pydantic.Field(alias="monthlyWeekdayRecurrence"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
