

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOrdinalSectionValueType(enum.StrEnum):
    """
    The following vars describe the section component of an ordinal (if exists). They are used to express situation where a page number has a section component, usually denoating the chapter number. For example pages 5-14, 5-15 will both have the common section 5. (If exists). The semantcis of the section variables correspond to that of the primary part of the ordinal. (Described above).
    """

    UNKNOWN_VALUE_TYPE = "UNKNOWN_VALUE_TYPE"
    LEGACY_PRE_VALUE = "LEGACY_PRE_VALUE"
    ROMAN = "ROMAN"
    ASCII = "ASCII"
    ALPHA = "ALPHA"
    LEGACY_POST_VALUE = "LEGACY_POST_VALUE"
    UNDEFINED_VALUE_TYPE = "UNDEFINED_VALUE_TYPE"
    CHINESE = "CHINESE"
    JAPANESE = "JAPANESE"
    KOREAN = "KOREAN"
    ARABIC_ARABIC = "ARABIC_ARABIC"

    def visit(
        self,
        unknown_value_type: typing.Callable[[], T_Result],
        legacy_pre_value: typing.Callable[[], T_Result],
        roman: typing.Callable[[], T_Result],
        ascii: typing.Callable[[], T_Result],
        alpha: typing.Callable[[], T_Result],
        legacy_post_value: typing.Callable[[], T_Result],
        undefined_value_type: typing.Callable[[], T_Result],
        chinese: typing.Callable[[], T_Result],
        japanese: typing.Callable[[], T_Result],
        korean: typing.Callable[[], T_Result],
        arabic_arabic: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocOrdinalSectionValueType.UNKNOWN_VALUE_TYPE:
            return unknown_value_type()
        if self is GoodocOrdinalSectionValueType.LEGACY_PRE_VALUE:
            return legacy_pre_value()
        if self is GoodocOrdinalSectionValueType.ROMAN:
            return roman()
        if self is GoodocOrdinalSectionValueType.ASCII:
            return ascii()
        if self is GoodocOrdinalSectionValueType.ALPHA:
            return alpha()
        if self is GoodocOrdinalSectionValueType.LEGACY_POST_VALUE:
            return legacy_post_value()
        if self is GoodocOrdinalSectionValueType.UNDEFINED_VALUE_TYPE:
            return undefined_value_type()
        if self is GoodocOrdinalSectionValueType.CHINESE:
            return chinese()
        if self is GoodocOrdinalSectionValueType.JAPANESE:
            return japanese()
        if self is GoodocOrdinalSectionValueType.KOREAN:
            return korean()
        if self is GoodocOrdinalSectionValueType.ARABIC_ARABIC:
            return arabic_arabic()
