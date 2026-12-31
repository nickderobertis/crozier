

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PublicAlertStatus(enum.StrEnum):
    ACTIVE = "active"
    RESOLVED = "resolved"

    def visit(self, active: typing.Callable[[], T_Result], resolved: typing.Callable[[], T_Result]) -> T_Result:
        if self is PublicAlertStatus.ACTIVE:
            return active()
        if self is PublicAlertStatus.RESOLVED:
            return resolved()
