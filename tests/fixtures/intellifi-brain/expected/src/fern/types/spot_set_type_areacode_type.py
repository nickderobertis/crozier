

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SpotSetTypeAreacodeType(enum.StrEnum):
    """
    Spot set type `areacode`; Matches Item with the same Area Code as specified by this set
    """

    AREACODE = "areacode"

    def visit(self, areacode: typing.Callable[[], T_Result]) -> T_Result:
        if self is SpotSetTypeAreacodeType.AREACODE:
            return areacode()
