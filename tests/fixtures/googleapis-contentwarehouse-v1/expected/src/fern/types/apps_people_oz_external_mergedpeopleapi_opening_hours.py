

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .apps_people_oz_external_mergedpeopleapi_opening_hours_period import (
    AppsPeopleOzExternalMergedpeopleapiOpeningHoursPeriod,
)


class AppsPeopleOzExternalMergedpeopleapiOpeningHours(UniversalBaseModel):
    """
    The periods that this place is open during the week. The periods are in chronological order, starting with today in the place-local timezone. An empty (but not absent) value indicates a place that is never open, e.g. because it is closed temporarily for renovations.
    """

    open_now: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="openNow"),
        pydantic.Field(
            alias="openNow",
            description="Is this place open right now? Always present unless we lack time-of-day or timezone data for these opening hours.",
        ),
    ] = None
    """
    Is this place open right now? Always present unless we lack time-of-day or timezone data for these opening hours.
    """

    periods: typing.Optional[typing.List[AppsPeopleOzExternalMergedpeopleapiOpeningHoursPeriod]] = None
    weekday_texts: typing_extensions.Annotated[
        typing.Optional[typing.List[str]],
        FieldMetadata(alias="weekdayTexts"),
        pydantic.Field(
            alias="weekdayTexts",
            description='Localized strings describing the opening hours of this place, one string for each day of the week. Will be empty if the hours are unknown or could not be converted to localized text. Example: "Sun: 18:00-06:00"',
        ),
    ] = None
    """
    Localized strings describing the opening hours of this place, one string for each day of the week. Will be empty if the hours are unknown or could not be converted to localized text. Example: "Sun: 18:00-06:00"
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
