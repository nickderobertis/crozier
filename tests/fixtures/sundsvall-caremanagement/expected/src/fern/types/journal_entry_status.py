

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class JournalEntryStatus(enum.StrEnum):
    """
    Write-protection status — WORKING is an editable working note, LOCKED is a finalised record
    """

    WORKING = "WORKING"
    LOCKED = "LOCKED"

    def visit(self, working: typing.Callable[[], T_Result], locked: typing.Callable[[], T_Result]) -> T_Result:
        if self is JournalEntryStatus.WORKING:
            return working()
        if self is JournalEntryStatus.LOCKED:
            return locked()
