

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeCurrencyRequestInstructionPriority(enum.StrEnum):
    """
    Indicator of the urgency or order of importance that the instructing party would like the instructed party to apply to the processing of the instruction.
    """

    NORMAL = "Normal"
    URGENT = "Urgent"

    def visit(self, normal: typing.Callable[[], T_Result], urgent: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeCurrencyRequestInstructionPriority.NORMAL:
            return normal()
        if self is AeCurrencyRequestInstructionPriority.URGENT:
            return urgent()
