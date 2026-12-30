

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeHourState(enum.StrEnum):
    """
    Note: This is marked as deprecated as we are moving into explicit parses using the `meridiem` field, and leave the inference over implicit parses to the grounding/resolution libraries.
    """

    UNAMBIGUOUS = "UNAMBIGUOUS"
    AMBIGUOUS = "AMBIGUOUS"
    CHANGEABLE = "CHANGEABLE"

    def visit(
        self,
        unambiguous: typing.Callable[[], T_Result],
        ambiguous: typing.Callable[[], T_Result],
        changeable: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeHourState.UNAMBIGUOUS:
            return unambiguous()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeHourState.AMBIGUOUS:
            return ambiguous()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeHourState.CHANGEABLE:
            return changeable()
