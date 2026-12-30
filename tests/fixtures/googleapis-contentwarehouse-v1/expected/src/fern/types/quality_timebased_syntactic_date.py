

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .quality_timebased_syntactic_date_date_range import QualityTimebasedSyntacticDateDateRange
from .quality_timebased_syntactic_date_position import QualityTimebasedSyntacticDatePosition


class QualityTimebasedSyntacticDate(UniversalBaseModel):
    """
    Next ID: 21
    """

    byline_date: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="bylineDate"),
        pydantic.Field(
            alias="bylineDate",
            description='The following field is set only when the byline date is different from the "date" field above. Currently this happens when the byline date is within the 24 hours of the crawl time, or close but not exactly the same as blog post date due to time zone. The syntactic date is never later than the crawl time. NOTE: If this field is set, use_as_byline_date will be meaningless, and better to be cleared.',
        ),
    ] = None
    """
    The following field is set only when the byline date is different from the "date" field above. Currently this happens when the byline date is within the 24 hours of the crawl time, or close but not exactly the same as blog post date due to time zone. The syntactic date is never later than the crawl time. NOTE: If this field is set, use_as_byline_date will be meaningless, and better to be cleared.
    """

    date: typing.Optional[str] = pydantic.Field(default=None)
    """
    The number of seconds since epoch (Jan 1, 1970). This can be negative to indicate a publication date that is before 1970. For example, the ones from NY Times archive: "http://select.nytimes.com/gst/abstract.html?res=F10B13FB3D5A10728FDDAF089" "4DD405B8588F1D3&scp=91&sq=world+war+II&st=p"
    """

    daterange: typing.Optional[QualityTimebasedSyntacticDateDateRange] = None
    debug_info: typing_extensions.Annotated[
        typing.Optional[str], FieldMetadata(alias="debugInfo"), pydantic.Field(alias="debugInfo")
    ] = None
    from_explicit_time_zone: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="fromExplicitTimeZone"),
        pydantic.Field(
            alias="fromExplicitTimeZone",
            description="If set to true, the source of the date has explicit time zone specification. Note: This is only used internally and should not be populated in docjoins.",
        ),
    ] = None
    """
    If set to true, the source of the date has explicit time zone specification. Note: This is only used internally and should not be populated in docjoins.
    """

    info: typing.Optional[int] = pydantic.Field(default=None)
    """
    Used to store extra information about the syntactic date. For now only two bits are set. Please refer to the encoding/decoding functions provided in: quality/timebased/syntacticdate/util.h Bit 1 = High confidence byline. This bit is set if the syntactic date has a byline date and this date is considered to be high confidence. Bit 2 = High confidence byline without content age. This bit is set if the syntactic date has a byline date and this date is considered to be high confidence without support from content age.
    """

    position: typing.Optional[QualityTimebasedSyntacticDatePosition] = None
    precision_mark: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="precisionMark"),
        pydantic.Field(alias="precisionMark", description="The precision mark should be of type PRECISION_MARK."),
    ] = None
    """
    The precision mark should be of type PRECISION_MARK.
    """

    syntactic_date_not_for_restrict: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="syntacticDateNotForRestrict"),
        pydantic.Field(
            alias="syntacticDateNotForRestrict",
            description="If this is true, do not use syntactic date in date restricts.",
        ),
    ] = None
    """
    If this is true, do not use syntactic date in date restricts.
    """

    time_zone_offset_seconds: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="timeZoneOffsetSeconds"),
        pydantic.Field(
            alias="timeZoneOffsetSeconds",
            description='Indicates the time zone offset in seconds applied to derive `date\' in UTC. Example: Annotation: "1pm PST" (UTC-8) => -8 * 3600 = -28800 Note: This is only used internally and should not be populated in docjoins.',
        ),
    ] = None
    """
    Indicates the time zone offset in seconds applied to derive `date' in UTC. Example: Annotation: "1pm PST" (UTC-8) => -8 * 3600 = -28800 Note: This is only used internally and should not be populated in docjoins.
    """

    trust_syntactic_date_in_ranking: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="trustSyntacticDateInRanking"),
        pydantic.Field(
            alias="trustSyntacticDateInRanking",
            description="This bit is set if we believe that the syntactic date is really high confidence, but does not qualify as a byline date.",
        ),
    ] = None
    """
    This bit is set if we believe that the syntactic date is really high confidence, but does not qualify as a byline date.
    """

    use_as_byline_date: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useAsBylineDate"),
        pydantic.Field(
            alias="useAsBylineDate", description="Whether this date is good for display as the snippet byline date."
        ),
    ] = None
    """
    Whether this date is good for display as the snippet byline date.
    """

    use_in_time_zone_guessing_mode: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useInTimeZoneGuessingMode"),
        pydantic.Field(
            alias="useInTimeZoneGuessingMode",
            description="This bit is set if the syntactic date is good to be used in site-level timezone guessing statistics calculation. (The date should be absolute date having a timestamp with hour and minute level information. It can come with or without time zone information, which is indicated in from_explicit_time_zone field defined below.)",
        ),
    ] = None
    """
    This bit is set if the syntactic date is good to be used in site-level timezone guessing statistics calculation. (The date should be absolute date having a timestamp with hour and minute level information. It can come with or without time zone information, which is indicated in from_explicit_time_zone field defined below.)
    """

    use_range_instead_of_date_for_restrict: typing_extensions.Annotated[
        typing.Optional[bool],
        FieldMetadata(alias="useRangeInsteadOfDateForRestrict"),
        pydantic.Field(
            alias="useRangeInsteadOfDateForRestrict",
            description="If true, the DateRange is used as date restrict, if false, the date is used as date restrict. Has no effect if syntactic_date_not_for_restrict is true.",
        ),
    ] = None
    """
    If true, the DateRange is used as date restrict, if false, the date is used as date restrict. Has no effect if syntactic_date_not_for_restrict is true.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
