

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType(enum.StrEnum):
    """
    Since datetime is a superset of date, time and date&time, this field is used to indicate which type the associated DateTime object belongs to.
    """

    UNSPECIFIED_TYPE = "UNSPECIFIED_TYPE"
    DATE = "DATE"
    TIME = "TIME"
    DATETIME = "DATETIME"

    def visit(
        self,
        unspecified_type: typing.Callable[[], T_Result],
        date: typing.Callable[[], T_Result],
        time: typing.Callable[[], T_Result],
        datetime: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType.UNSPECIFIED_TYPE:
            return unspecified_type()
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType.DATE:
            return date()
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType.TIME:
            return time()
        if self is NlpSemanticParsingProtoActionsOnGoogleDateTimePropertyDatetimeType.DATETIME:
            return datetime()
