

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .nlp_semantic_parsing_datetime_non_gregorian_date_chinese_month import (
    NlpSemanticParsingDatetimeNonGregorianDateChineseMonth,
)
from .nlp_semantic_parsing_datetime_non_gregorian_date_hebrew_month import (
    NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth,
)
from .nlp_semantic_parsing_datetime_non_gregorian_date_islamic_month import (
    NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth,
)


class NlpSemanticParsingDatetimeNonGregorianDate(UniversalBaseModel):
    """
    Non-Gregorian dates are similar to AbsoluteDateTime, but use non-Gregorian calendars.
    """

    chinese_month: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeNonGregorianDateChineseMonth],
        FieldMetadata(alias="chineseMonth"),
        pydantic.Field(alias="chineseMonth"),
    ] = None
    day: typing.Optional[int] = pydantic.Field(default=None)
    """
    The day is the offset within the month, same as in Gregorian calendars.
    """

    hebrew_month: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeNonGregorianDateHebrewMonth],
        FieldMetadata(alias="hebrewMonth"),
        pydantic.Field(alias="hebrewMonth"),
    ] = None
    islamic_month: typing_extensions.Annotated[
        typing.Optional[NlpSemanticParsingDatetimeNonGregorianDateIslamicMonth],
        FieldMetadata(alias="islamicMonth"),
        pydantic.Field(alias="islamicMonth"),
    ] = None
    year: typing.Optional[int] = pydantic.Field(default=None)
    """
    The year is relative to the calendar (e.g. 5777 for Hebrew calendar).
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
