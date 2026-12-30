

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeResolutionPropertiesMeridiem(enum.StrEnum):
    """
    Simple enum container for exporting meridiem mentions. Note: this is marked as deprecated as we are moving to properly parse expressions with explicit meridiem information.
    """

    INVALID_MERIDIEM = "INVALID_MERIDIEM"
    AM = "AM"
    PM = "PM"

    def visit(
        self,
        invalid_meridiem: typing.Callable[[], T_Result],
        am: typing.Callable[[], T_Result],
        pm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMeridiem.INVALID_MERIDIEM:
            return invalid_meridiem()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMeridiem.AM:
            return am()
        if self is NlpSemanticParsingDatetimeResolutionPropertiesMeridiem.PM:
            return pm()
