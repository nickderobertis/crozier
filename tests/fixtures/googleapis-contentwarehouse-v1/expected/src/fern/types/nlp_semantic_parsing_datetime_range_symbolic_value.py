

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeRangeSymbolicValue(enum.StrEnum):
    """
    The field is set if the range is the result of resolving/grounding a relative datetime expression referring to a part of the day. E.g. "morning", "afternoon", "evening", "night", "tonight", etc.
    """

    NO_SYMBOLIC_DATETIME = "NO_SYMBOLIC_DATETIME"
    SYMBOLIC_MORNING = "SYMBOLIC_MORNING"
    SYMBOLIC_AFTERNOON = "SYMBOLIC_AFTERNOON"
    SYMBOLIC_EVENING = "SYMBOLIC_EVENING"
    SYMBOLIC_NIGHT = "SYMBOLIC_NIGHT"
    DELETED5 = "DELETED_5"

    def visit(
        self,
        no_symbolic_datetime: typing.Callable[[], T_Result],
        symbolic_morning: typing.Callable[[], T_Result],
        symbolic_afternoon: typing.Callable[[], T_Result],
        symbolic_evening: typing.Callable[[], T_Result],
        symbolic_night: typing.Callable[[], T_Result],
        deleted5: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeRangeSymbolicValue.NO_SYMBOLIC_DATETIME:
            return no_symbolic_datetime()
        if self is NlpSemanticParsingDatetimeRangeSymbolicValue.SYMBOLIC_MORNING:
            return symbolic_morning()
        if self is NlpSemanticParsingDatetimeRangeSymbolicValue.SYMBOLIC_AFTERNOON:
            return symbolic_afternoon()
        if self is NlpSemanticParsingDatetimeRangeSymbolicValue.SYMBOLIC_EVENING:
            return symbolic_evening()
        if self is NlpSemanticParsingDatetimeRangeSymbolicValue.SYMBOLIC_NIGHT:
            return symbolic_night()
        if self is NlpSemanticParsingDatetimeRangeSymbolicValue.DELETED5:
            return deleted5()
