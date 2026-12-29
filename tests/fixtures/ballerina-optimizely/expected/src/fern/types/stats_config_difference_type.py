

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StatsConfigDifferenceType(enum.StrEnum):
    """
    The type of test to compare the variant to baseline
    """

    ABSOLUTE = "absolute"
    RELATIVE = "relative"

    def visit(self, absolute: typing.Callable[[], T_Result], relative: typing.Callable[[], T_Result]) -> T_Result:
        if self is StatsConfigDifferenceType.ABSOLUTE:
            return absolute()
        if self is StatsConfigDifferenceType.RELATIVE:
            return relative()
