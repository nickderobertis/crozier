

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .knowledge_answers_date_type_sub_type import KnowledgeAnswersDateTypeSubType
from .nlp_meaning_component_specific_contracts import NlpMeaningComponentSpecificContracts
from .nlp_meaning_meaning_remodelings import NlpMeaningMeaningRemodelings


class KnowledgeAnswersDateType(UniversalBaseModel):
    """
    A DateType configures a value whose type is intended to be a date. LINT.IfChange Next id: 17
    """

    allow_all_range_resolutions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAllRangeResolutions"),
        pydantic.Field(
            alias="allowAllRangeResolutions", description="If true, will allow all resolutions that are ranges."
        ),
    ] = None
    """
    If true, will allow all resolutions that are ranges.
    """

    allow_all_resolutions: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAllResolutions"),
        pydantic.Field(
            alias="allowAllResolutions",
            description="If true, overrides all other options in this message and allows any kind of DateTime annotation.",
        ),
    ] = None
    """
    If true, overrides all other options in this message and allows any kind of DateTime annotation.
    """

    allow_all_resolutions_except_holidays: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAllResolutionsExceptHolidays"),
        pydantic.Field(
            alias="allowAllResolutionsExceptHolidays",
            description="If true, will allow all resolutions except holidays.",
        ),
    ] = None
    """
    If true, will allow all resolutions except holidays.
    """

    allow_all_resolutions_without4digit24hr_time: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAllResolutionsWithout4digit24hrTime"),
        pydantic.Field(
            alias="allowAllResolutionsWithout4digit24hrTime",
            description="If true, will allow resolutions that aren't contiguous sequences of 4 digits annotated as 24-hr times. These are often mis-interpreted years or postcodes.",
        ),
    ] = None
    """
    If true, will allow resolutions that aren't contiguous sequences of 4 digits annotated as 24-hr times. These are often mis-interpreted years or postcodes.
    """

    allow_all_resolutions_without_time: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowAllResolutionsWithoutTime"),
        pydantic.Field(
            alias="allowAllResolutionsWithoutTime",
            description="If true, will allow resolutions without an explicit hour. Symbolic ranges such as [this evening] are not considered as explicit hour, but the range [1-3pm] is considered as explicit.",
        ),
    ] = None
    """
    If true, will allow resolutions without an explicit hour. Symbolic ranges such as [this evening] are not considered as explicit hour, but the range [1-3pm] is considered as explicit.
    """

    allow_day_resolution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowDayResolution"),
        pydantic.Field(
            alias="allowDayResolution",
            description='If true, will parse a mention to DateTime of resolution day. This allows parsing strings like "August 30th", "2012-12-25";',
        ),
    ] = None
    """
    If true, will parse a mention to DateTime of resolution day. This allows parsing strings like "August 30th", "2012-12-25";
    """

    allow_day_resolution_except_holidays_or_ordinal: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowDayResolutionExceptHolidaysOrOrdinal"),
        pydantic.Field(
            alias="allowDayResolutionExceptHolidaysOrOrdinal",
            description='If true, will allow day resolutions except holidays or ordinal numbers, such as "today", "December 13", but "Christmas", "first" are not allowed.',
        ),
    ] = None
    """
    If true, will allow day resolutions except holidays or ordinal numbers, such as "today", "December 13", but "Christmas", "first" are not allowed.
    """

    allow_hour_resolution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowHourResolution"),
        pydantic.Field(
            alias="allowHourResolution",
            description='If true, will allow resolutions with an explicit hour such as "8am", "5pm".',
        ),
    ] = None
    """
    If true, will allow resolutions with an explicit hour such as "8am", "5pm".
    """

    allow_month_resolution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowMonthResolution"),
        pydantic.Field(
            alias="allowMonthResolution",
            description='If true, will parse a mention to DateTime of resolution month. This allows parsing strings like "this August", "2012-12";',
        ),
    ] = None
    """
    If true, will parse a mention to DateTime of resolution month. This allows parsing strings like "this August", "2012-12";
    """

    allow_now_resolution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowNowResolution"),
        pydantic.Field(
            alias="allowNowResolution", description='If true, will allow "now" resolutions, but not any other time'
        ),
    ] = None
    """
    If true, will allow "now" resolutions, but not any other time
    """

    allow_symbolic_time: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowSymbolicTime"),
        pydantic.Field(
            alias="allowSymbolicTime", description='If true, will allow symbolic time resolutions such as "tonight".'
        ),
    ] = None
    """
    If true, will allow symbolic time resolutions such as "tonight".
    """

    allow_time_resolutions_without_explicit_timezone: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowTimeResolutionsWithoutExplicitTimezone"),
        pydantic.Field(
            alias="allowTimeResolutionsWithoutExplicitTimezone",
            description="If true, will allow time resolutions without an explicit timezone.",
        ),
    ] = None
    """
    If true, will allow time resolutions without an explicit timezone.
    """

    allow_year_resolution: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="allowYearResolution"),
        pydantic.Field(
            alias="allowYearResolution",
            description='If true, will parse a mention to DateTime of resolution year. This allows parsing strings like "Next year ", "2010";',
        ),
    ] = None
    """
    If true, will parse a mention to DateTime of resolution year. This allows parsing strings like "Next year ", "2010";
    """

    component_specific_contracts: typing_extensions.Annotated[
        typing.Optional[NlpMeaningComponentSpecificContracts],
        FieldMetadata(alias="componentSpecificContracts"),
        pydantic.Field(
            alias="componentSpecificContracts",
            description="Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.",
        ),
    ] = None
    """
    Contains data about the contracts that this ValueType level is available for. For more information see go/contract-based-conformance.
    """

    remodelings: typing.Optional[NlpMeaningMeaningRemodelings] = pydantic.Field(default=None)
    """
    Contains data about current schema remodelings at this ValueType level. For more information see go/meaning-remodeling-framework.
    """

    sub_type: typing_extensions.Annotated[
        typing.Optional[KnowledgeAnswersDateTypeSubType],
        FieldMetadata(alias="subType"),
        pydantic.Field(alias="subType"),
    ] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
