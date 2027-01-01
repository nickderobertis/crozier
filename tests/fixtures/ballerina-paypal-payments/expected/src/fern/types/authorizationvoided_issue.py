

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationvoidedIssue(enum.StrEnum):
    AUTHORIZATION_VOIDED = "AUTHORIZATION_VOIDED"

    def visit(self, authorization_voided: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationvoidedIssue.AUTHORIZATION_VOIDED:
            return authorization_voided()
