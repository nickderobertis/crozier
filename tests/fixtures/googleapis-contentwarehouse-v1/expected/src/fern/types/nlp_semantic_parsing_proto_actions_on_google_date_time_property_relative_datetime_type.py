

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType(enum.StrEnum):
    """
    The relative relationship between this DateTime value and DateTime&Timezone info provided in ClassifyRequest.
    """

    UNSPECIFIED_RELATIVE_TYPE = "UNSPECIFIED_RELATIVE_TYPE"
    RECENT = "RECENT"
    FUTURE_OR_NOW = "FUTURE_OR_NOW"
    PARTIAL = "PARTIAL"

    def visit(
        self,
        unspecified_relative_type: typing.Callable[[], T_Result],
        recent: typing.Callable[[], T_Result],
        future_or_now: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType.UNSPECIFIED_RELATIVE_TYPE:
            return unspecified_relative_type()
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType.RECENT:
            return recent()
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType.FUTURE_OR_NOW:
            return future_or_now()
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyRelativeDatetimeType.PARTIAL:
            return partial()
