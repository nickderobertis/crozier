

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AxisConvention(enum.StrEnum):
    """
    List of Ids to delete
    """

    OPENCV = "OPENCV"
    UNITY = "UNITY"

    def visit(self, opencv: typing.Callable[[], T_Result], unity: typing.Callable[[], T_Result]) -> T_Result:
        if self is AxisConvention.OPENCV:
            return opencv()
        if self is AxisConvention.UNITY:
            return unity()
