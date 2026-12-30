

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SocialGraphApiProtoPronounEntryPronounType(enum.StrEnum):
    """
    The pronoun entry type that the user has selected. This indicates which locale-independent classification of pronoun was selected (or optionally, if it is a custom field).
    """

    UNKNOWN = "UNKNOWN"
    CUSTOM = "CUSTOM"
    FEMININE = "FEMININE"
    MASCULINE = "MASCULINE"
    NEUTRAL = "NEUTRAL"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        custom: typing.Callable[[], T_Result],
        feminine: typing.Callable[[], T_Result],
        masculine: typing.Callable[[], T_Result],
        neutral: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SocialGraphApiProtoPronounEntryPronounType.UNKNOWN:
            return unknown()
        if self is SocialGraphApiProtoPronounEntryPronounType.CUSTOM:
            return custom()
        if self is SocialGraphApiProtoPronounEntryPronounType.FEMININE:
            return feminine()
        if self is SocialGraphApiProtoPronounEntryPronounType.MASCULINE:
            return masculine()
        if self is SocialGraphApiProtoPronounEntryPronounType.NEUTRAL:
            return neutral()
