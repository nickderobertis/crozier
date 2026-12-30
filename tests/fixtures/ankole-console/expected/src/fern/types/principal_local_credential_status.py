

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PrincipalLocalCredentialStatus(enum.StrEnum):
    ACTIVE = "active"
    MUST_CHANGE = "must_change"

    def visit(self, active: typing.Callable[[], T_Result], must_change: typing.Callable[[], T_Result]) -> T_Result:
        if self is PrincipalLocalCredentialStatus.ACTIVE:
            return active()
        if self is PrincipalLocalCredentialStatus.MUST_CHANGE:
            return must_change()
