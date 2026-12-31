

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateWarningRequestStatus(enum.StrEnum):
    OPEN = "OPEN"
    ACKNOWLEDGED = "ACKNOWLEDGED"
    CLOSED = "CLOSED"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        acknowledged: typing.Callable[[], T_Result],
        closed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateWarningRequestStatus.OPEN:
            return open()
        if self is UpdateWarningRequestStatus.ACKNOWLEDGED:
            return acknowledged()
        if self is UpdateWarningRequestStatus.CLOSED:
            return closed()
