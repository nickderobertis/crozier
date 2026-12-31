

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WarningStatus(enum.StrEnum):
    """
    The warning status (machine code; use statusDisplayName for the label)
    """

    OPEN = "OPEN"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    CLOSED = "CLOSED"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        acknowledged: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WarningStatus.OPEN:
            return open()
        if self is WarningStatus.ACKNOWLEDGED:
            return acknowledged()
        if self is WarningStatus.CLOSED:
            return closed()
