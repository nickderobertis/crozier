

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_date import AssistantApiDate
from .assistant_api_time_of_day import AssistantApiTimeOfDay
from .assistant_api_time_zone import AssistantApiTimeZone


class AssistantApiDateTime(UniversalBaseModel):
    """
    A date-time specification, combining a date and civil time (relative to a given timezone).
    """

    date: typing.Optional[AssistantApiDate] = pydantic.Field(default=None)
    """
    A Gregorian calendar date.
    """

    time_of_day: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimeOfDay],
        FieldMetadata(alias="timeOfDay"),
        pydantic.Field(alias="timeOfDay", description="A civil time relative to a timezone."),
    ] = None
    """
    A civil time relative to a timezone.
    """

    time_zone: typing_extensions.Annotated[
        typing.Optional[AssistantApiTimeZone],
        FieldMetadata(alias="timeZone"),
        pydantic.Field(alias="timeZone", description="A time zone in IANA format."),
    ] = None
    """
    A time zone in IANA format.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
