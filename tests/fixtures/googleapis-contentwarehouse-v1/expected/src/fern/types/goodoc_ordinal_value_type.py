

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOrdinalValueType(enum.StrEnum):
    """
    A value type from the Type enum above.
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
        if self is GoodocOrdinalValueType.UNKNOWN_VALUE_TYPE:
            return unknown_value_type()
        if self is GoodocOrdinalValueType.LEGACY_PRE_VALUE:
            return legacy_pre_value()
        if self is GoodocOrdinalValueType.ROMAN:
            return roman()
        if self is GoodocOrdinalValueType.ASCII:
            return ascii()
        if self is GoodocOrdinalValueType.ALPHA:
            return alpha()
        if self is GoodocOrdinalValueType.LEGACY_POST_VALUE:
            return legacy_post_value()
        if self is GoodocOrdinalValueType.UNDEFINED_VALUE_TYPE:
            return undefined_value_type()
        if self is GoodocOrdinalValueType.CHINESE:
            return chinese()
        if self is GoodocOrdinalValueType.JAPANESE:
            return japanese()
        if self is GoodocOrdinalValueType.KOREAN:
            return korean()
        if self is GoodocOrdinalValueType.ARABIC_ARABIC:
            return arabic_arabic()
