

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PermitStatus(enum.StrEnum):
    """
    Status
    """

    ACTIVE = "ACTIVE"
    REVOKED = "REVOKED"

    def visit(self, active: typing.Callable[[], T_Result], revoked: typing.Callable[[], T_Result]) -> T_Result:
        if self is PermitStatus.ACTIVE:
            return active()
        if self is PermitStatus.REVOKED:
            return revoked()
