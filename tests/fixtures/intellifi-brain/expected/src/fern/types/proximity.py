

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Proximity(enum.StrEnum):
    """
    Strongest proximity of all 'child' presences. This is a rough estimate on the distance from the item to the receiver.
    """

    FAR = "far"
    NEAR = "near"
    IMMEDIATE = "immediate"

    def visit(
        self,
        far: typing.Callable[[], T_Result],
        near: typing.Callable[[], T_Result],
        immediate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Proximity.FAR:
            return far()
        if self is Proximity.NEAR:
            return near()
        if self is Proximity.IMMEDIATE:
            return immediate()
