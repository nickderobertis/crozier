

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationType(enum.StrEnum):
    """
    The notification types.
    """

    NEW_FEATURE = "new_feature"
    BUG_FIX = "bug_fix"
    SETTLEMENT = "settlement"
    GENERAL = "general"
    MAINTENANCE = "maintenance"
    MARKET = "market"

    def visit(
        self,
        new_feature: typing.Callable[[], T_Result],
        bug_fix: typing.Callable[[], T_Result],
        settlement: typing.Callable[[], T_Result],
        general: typing.Callable[[], T_Result],
        maintenance: typing.Callable[[], T_Result],
        market: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationType.NEW_FEATURE:
            return new_feature()
        if self is NotificationType.BUG_FIX:
            return bug_fix()
        if self is NotificationType.SETTLEMENT:
            return settlement()
        if self is NotificationType.GENERAL:
            return general()
        if self is NotificationType.MAINTENANCE:
            return maintenance()
        if self is NotificationType.MARKET:
            return market()
