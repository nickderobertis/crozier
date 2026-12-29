

from __future__ import annotations

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_absolute_date_time_deleted11 import (
    NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11,
)
from .nlp_semantic_parsing_datetime_absolute_date_time_hour_state import (
    NlpSemanticParsingDatetimeAbsoluteDateTimeHourState,
)
from .nlp_semantic_parsing_datetime_absolute_date_time_meridiem import (
    NlpSemanticParsingDatetimeAbsoluteDateTimeMeridiem,
)
from .nlp_semantic_parsing_datetime_absolute_date_time_modifier import (
    NlpSemanticParsingDatetimeAbsoluteDateTimeModifier,
)
from .nlp_semantic_parsing_datetime_absolute_date_time_month import NlpSemanticParsingDatetimeAbsoluteDateTimeMonth
from .nlp_semantic_parsing_datetime_absolute_date_time_quarter import NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter
from .nlp_semantic_parsing_datetime_absolute_date_time_range_modifier import (
    NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier,
)
from .nlp_semantic_parsing_datetime_absolute_date_time_season import NlpSemanticParsingDatetimeAbsoluteDateTimeSeason
from .nlp_semantic_parsing_datetime_absolute_date_time_weekday import NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday
from .nlp_semantic_parsing_datetime_holiday import NlpSemanticParsingDatetimeHoliday
from .nlp_semantic_parsing_datetime_non_gregorian_date import NlpSemanticParsingDatetimeNonGregorianDate


class NlpSemanticParsingDatetimeAbsoluteDateTime(UniversalBaseModel):
    """
    AbsoluteDateTime represents the resolved date/time expressions that need no further calculation. It has a section for date and a section for time. The date section will always be filled; if the time section is filled, hour is always filled; for (minute, second, partial_second), they are optional with a zero default value. But if partial_second is filled, (minute, second) must be filled, even they are 0s; if second is filled, minute must be filled. Next field#: 22.
    """

    allow_personal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowPersonal"),
        pydantic.Field(
            alias="allowPersonal",
            description="allow_personal determines if personal datetimes are allowed to be used in the resolution of the personal datetime. If allow_personal is false and a personal date exists, the entire parse will be thrown out.",
        ),
    ] = None
    """
    allow_personal determines if personal datetimes are allowed to be used in the resolution of the personal datetime. If allow_personal is false and a personal date exists, the entire parse will be thrown out.
    """

    day: typing.Optional[int] = None
    deleted11: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeDeleted11] = pydantic.Field(default=None)
    """
    Deprecated fields. Do NOT use.
    """

    holiday: typing.Optional[NlpSemanticParsingDatetimeHoliday] = pydantic.Field(default=None)
    """
    season, quarters and holidays will be soon handled as fetched relative datetimes and will be removed from the AbsoluteDateTime message.
    """

    hour: typing.Optional[int] = pydantic.Field(default=None)
    """
    Time is 24-hour military time.
    """

    hour_state: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeHourState],
        FieldMetadata(alias="hourState"),
        pydantic.Field(
            alias="hourState",
            description="Note: This is marked as deprecated as we are moving into explicit parses using the `meridiem` field, and leave the inference over implicit parses to the grounding/resolution libraries.",
        ),
    ] = None
    """
    Note: This is marked as deprecated as we are moving into explicit parses using the `meridiem` field, and leave the inference over implicit parses to the grounding/resolution libraries.
    """

    is_bc: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="isBc"),
        pydantic.Field(
            alias="isBc",
            description="|is_bc| is true if and only the date is Before Christ/Common Era. If |is_bc| is true, only year is meaningful in this proto, as Gregorian calendar is only meaningful for A.D. date/times.",
        ),
    ] = None
    """
    |is_bc| is true if and only the date is Before Christ/Common Era. If |is_bc| is true, only year is meaningful in this proto, as Gregorian calendar is only meaningful for A.D. date/times.
    """

    meridiem: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeMeridiem] = pydantic.Field(default=None)
    """
    For expressions such as "am", "pm". Note: the name "meridiem" has been taken by a field in message ResolutionProperties. Examples: * "9 am": point { hour: 9 meridiem: AM hour_state: UNAMBIGUOUS }
    """

    minute: typing.Optional[int] = None
    modifier: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeModifier] = pydantic.Field(default=None)
    """
    For expressions such as "around 2 pm".
    """

    month: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeMonth] = None
    non_gregorian_date: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeNonGregorianDate],
        FieldMetadata(alias="nonGregorianDate"),
        pydantic.Field(
            alias="nonGregorianDate",
            description="If present then: 1) the incoming non-Gregorian datetime will be converted to Gregorian. 2) exported DateTimeProperty fields will contain the converted Gregorian datetime. 3) DateTimeProperty.source_calendar will be set to the calendar-system that was used to specify the non-Gregorian date.",
        ),
    ] = None
    """
    If present then: 1) the incoming non-Gregorian datetime will be converted to Gregorian. 2) exported DateTimeProperty fields will contain the converted Gregorian datetime. 3) DateTimeProperty.source_calendar will be set to the calendar-system that was used to specify the non-Gregorian date.
    """

    partial_second: typing_extensions.Annotated[
        typing.Optional[float], FieldMetadata(alias="partialSecond"), pydantic.Field(alias="partialSecond")
    ] = None
    properties: typing.Optional["NlpSemanticParsingDatetimeDateTimeProperty"] = None
    quarter: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeQuarter] = None
    range_modifier: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeRangeModifier],
        FieldMetadata(alias="rangeModifier"),
        pydantic.Field(
            alias="rangeModifier",
            description='Modifier that return the appropriate subrange. For more information, see the description of RangeOfDateTimeModifier. Example: * *early* 2020 * *early* on March 20th When a point have a range_modifier field, the resolution library will expand the point into the widest range in contains. For example, in the case of a single date point like "April 22nd, 2022", the point will be transformed into a range with: - "begin: April 22nd 2022 00:00:00h" - "end: April 22nd 2022 23:59:59h" The modifier will then be applied over that range.',
        ),
    ] = None
    """
    Modifier that return the appropriate subrange. For more information, see the description of RangeOfDateTimeModifier. Example: * *early* 2020 * *early* on March 20th When a point have a range_modifier field, the resolution library will expand the point into the widest range in contains. For example, in the case of a single date point like "April 22nd, 2022", the point will be transformed into a range with: - "begin: April 22nd 2022 00:00:00h" - "end: April 22nd 2022 23:59:59h" The modifier will then be applied over that range.
    """

    season: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeSeason] = None
    second: typing.Optional[int] = None
    timezone: typing.Optional[str] = pydantic.Field(default=None)
    """
    A string representation of the timezone information, see i18n/identifiers/timezones.{h,cc}.
    """

    weekday: typing.Optional[NlpSemanticParsingDatetimeAbsoluteDateTimeWeekday] = pydantic.Field(default=None)
    """
    The |weekday| field is populated to indicate that a day-of-the-week is explicitly mentioned in an absolute date utterance, such as [Tuesday, July 6th, 2021]. Note that when a day-of-the-week is included in other, non-absolute-date expressions, such as [on Tuesday], then this this field is not populated (and in fact an AbsoluteDateTime is not used at all.) Note: This field is populated only when the original expression contains a day-of-the-week. It is not populated by the grounding library to indicate that the date happens to be a Tuesday. Examples: * "Tuesday, July 6th 2021" --> the day of the week is part of an absolute date expression, so this field is populated: point { year: 2021 month: JULY day: 6 weekday: TUESDAY } * "on Tuesday" --> the day of the week is not part of an absolute date expression, so it is interpreted as a relative datetime: relative { fetched { target { weekday: TUESDAY } } }
    """

    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    Date.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


from .nlp_semantic_parsing_datetime_date_time import NlpSemanticParsingDatetimeDateTime
from .nlp_semantic_parsing_datetime_date_time_property import NlpSemanticParsingDatetimeDateTimeProperty
from .nlp_semantic_parsing_datetime_fetched_relative_date_time import NlpSemanticParsingDatetimeFetchedRelativeDateTime
from .nlp_semantic_parsing_datetime_range import NlpSemanticParsingDatetimeRange
from .nlp_semantic_parsing_datetime_recurrent import NlpSemanticParsingDatetimeRecurrent
from .nlp_semantic_parsing_datetime_relative_date_time import NlpSemanticParsingDatetimeRelativeDateTime
from .nlp_semantic_parsing_datetime_resolution_properties import NlpSemanticParsingDatetimeResolutionProperties
from .nlp_semantic_parsing_datetime_shifted_relative_date_time import NlpSemanticParsingDatetimeShiftedRelativeDateTime

update_forward_refs(
    NlpSemanticParsingDatetimeAbsoluteDateTime,
    NlpSemanticParsingDatetimeDateTime=NlpSemanticParsingDatetimeDateTime,
    NlpSemanticParsingDatetimeDateTimeProperty=NlpSemanticParsingDatetimeDateTimeProperty,
    NlpSemanticParsingDatetimeFetchedRelativeDateTime=NlpSemanticParsingDatetimeFetchedRelativeDateTime,
    NlpSemanticParsingDatetimeRange=NlpSemanticParsingDatetimeRange,
    NlpSemanticParsingDatetimeRecurrent=NlpSemanticParsingDatetimeRecurrent,
    NlpSemanticParsingDatetimeRelativeDateTime=NlpSemanticParsingDatetimeRelativeDateTime,
    NlpSemanticParsingDatetimeResolutionProperties=NlpSemanticParsingDatetimeResolutionProperties,
    NlpSemanticParsingDatetimeShiftedRelativeDateTime=NlpSemanticParsingDatetimeShiftedRelativeDateTime,
)
