

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeDateTimePropertyRelationToReference(enum.StrEnum):
    UNDEFINED = "UNDEFINED"
    CLOSEST_FUTURE = "CLOSEST_FUTURE"
    CLOSEST_PAST = "CLOSEST_PAST"
    OTHER_FUTURE = "OTHER_FUTURE"
    OTHER_PAST = "OTHER_PAST"

    def visit(
        self,
        undefined: typing.Callable[[], T_Result],
        closest_future: typing.Callable[[], T_Result],
        closest_past: typing.Callable[[], T_Result],
        other_future: typing.Callable[[], T_Result],
        other_past: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeDateTimePropertyRelationToReference.UNDEFINED:
            return undefined()
        if self is NlpSemanticParsingDatetimeDateTimePropertyRelationToReference.CLOSEST_FUTURE:
            return closest_future()
        if self is NlpSemanticParsingDatetimeDateTimePropertyRelationToReference.CLOSEST_PAST:
            return closest_past()
        if self is NlpSemanticParsingDatetimeDateTimePropertyRelationToReference.OTHER_FUTURE:
            return other_future()
        if self is NlpSemanticParsingDatetimeDateTimePropertyRelationToReference.OTHER_PAST:
            return other_past()
