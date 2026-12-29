

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventInboxArrivedType(enum.StrEnum):
    INBOX_ARRIVED = "inbox.arrived"

    def visit(self, inbox_arrived: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventInboxArrivedType.INBOX_ARRIVED:
            return inbox_arrived()
