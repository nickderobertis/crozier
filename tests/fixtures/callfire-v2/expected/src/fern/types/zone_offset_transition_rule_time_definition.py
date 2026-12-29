

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ZoneOffsetTransitionRuleTimeDefinition(enum.StrEnum):
    """
    ~
    """

    UTC = "UTC"
    WALL = "WALL"
    STANDARD = "STANDARD"

    def visit(
        self,
        utc: typing.Callable[[], T_Result],
        wall: typing.Callable[[], T_Result],
        standard: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ZoneOffsetTransitionRuleTimeDefinition.UTC:
            return utc()
        if self is ZoneOffsetTransitionRuleTimeDefinition.WALL:
            return wall()
        if self is ZoneOffsetTransitionRuleTimeDefinition.STANDARD:
            return standard()
