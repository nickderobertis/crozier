

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DocumentStatus(enum.StrEnum):
    """
    Write-protection status — WORKING is an editable draft, LOCKED is a finalised record
    """

    WORKING = "WORKING"
    LOCKED = "LOCKED"

    def visit(self, working: typing.Callable[[], T_Result], locked: typing.Callable[[], T_Result]) -> T_Result:
        if self is DocumentStatus.WORKING:
            return working()
        if self is DocumentStatus.LOCKED:
            return locked()
