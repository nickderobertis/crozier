

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationJobItemStatus(enum.StrEnum):
    ACTIVE = "active"
    CANCELLED = "cancelled"
    EXPIRED = "expired"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        expired: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AutomationJobItemStatus.ACTIVE:
            return active()
        if self is AutomationJobItemStatus.CANCELLED:
            return cancelled()
        if self is AutomationJobItemStatus.EXPIRED:
            return expired()
