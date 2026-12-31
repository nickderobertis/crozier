

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateInfoStatus(enum.StrEnum):
    AVAILABLE = "available"
    CURRENT = "current"
    UNKNOWN = "unknown"
    DISABLED = "disabled"

    def visit(
        self,
        available: typing.Callable[[], T_Result],
        current: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
        disabled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateInfoStatus.AVAILABLE:
            return available()
        if self is UpdateInfoStatus.CURRENT:
            return current()
        if self is UpdateInfoStatus.UNKNOWN:
            return unknown()
        if self is UpdateInfoStatus.DISABLED:
            return disabled()
