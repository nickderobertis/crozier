

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PlanningSickLeaveLevel(enum.StrEnum):
    """
    Level of sick leave (percent)
    """

    ONE_HUNDRED = "100"
    SEVENTY_FIVE = "75"
    FIFTY = "50"
    TWENTY_FIVE = "25"

    def visit(
        self,
        one_hundred: typing.Callable[[], T_Result],
        seventy_five: typing.Callable[[], T_Result],
        fifty: typing.Callable[[], T_Result],
        twenty_five: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PlanningSickLeaveLevel.ONE_HUNDRED:
            return one_hundred()
        if self is PlanningSickLeaveLevel.SEVENTY_FIVE:
            return seventy_five()
        if self is PlanningSickLeaveLevel.FIFTY:
            return fifty()
        if self is PlanningSickLeaveLevel.TWENTY_FIVE:
            return twenty_five()
