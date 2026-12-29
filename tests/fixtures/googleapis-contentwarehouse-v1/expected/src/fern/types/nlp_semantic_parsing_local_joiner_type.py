

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingLocalJoinerType(enum.StrEnum):
    IN = "IN"
    NEAR = "NEAR"
    NEAREST = "NEAREST"
    BETWEEN = "BETWEEN"
    JUNCTION = "JUNCTION"
    UNION = "UNION"
    OTHER_JOINER = "OTHER_JOINER"
    EMPTY_JOINER = "EMPTY_JOINER"

    def visit(
        self,
        in_: typing.Callable[[], T_Result],
        near: typing.Callable[[], T_Result],
        nearest: typing.Callable[[], T_Result],
        between: typing.Callable[[], T_Result],
        junction: typing.Callable[[], T_Result],
        union: typing.Callable[[], T_Result],
        other_joiner: typing.Callable[[], T_Result],
        empty_joiner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingLocalJoinerType.IN:
            return in_()
        if self is NlpSemanticParsingLocalJoinerType.NEAR:
            return near()
        if self is NlpSemanticParsingLocalJoinerType.NEAREST:
            return nearest()
        if self is NlpSemanticParsingLocalJoinerType.BETWEEN:
            return between()
        if self is NlpSemanticParsingLocalJoinerType.JUNCTION:
            return junction()
        if self is NlpSemanticParsingLocalJoinerType.UNION:
            return union()
        if self is NlpSemanticParsingLocalJoinerType.OTHER_JOINER:
            return other_joiner()
        if self is NlpSemanticParsingLocalJoinerType.EMPTY_JOINER:
            return empty_joiner()
