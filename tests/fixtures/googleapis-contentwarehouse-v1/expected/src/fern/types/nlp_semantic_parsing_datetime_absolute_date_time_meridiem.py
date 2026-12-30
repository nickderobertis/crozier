

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingDatetimeAbsoluteDateTimeMeridiem(enum.StrEnum):
    """
    For expressions such as "am", "pm". Note: the name "meridiem" has been taken by a field in message ResolutionProperties. Examples: * "9 am": point { hour: 9 meridiem: AM hour_state: UNAMBIGUOUS }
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
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeMeridiem.INVALID_MERIDIEM:
            return invalid_meridiem()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeMeridiem.AM:
            return am()
        if self is NlpSemanticParsingDatetimeAbsoluteDateTimeMeridiem.PM:
            return pm()
