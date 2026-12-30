

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NotificationPriority(enum.StrEnum):
    """
    The notification priorities.
    """

    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"

    def visit(
        self,
        low: typing.Callable[[], T_Result],
        medium: typing.Callable[[], T_Result],
        high: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NotificationPriority.LOW:
            return low()
        if self is NotificationPriority.MEDIUM:
            return medium()
        if self is NotificationPriority.HIGH:
            return high()
