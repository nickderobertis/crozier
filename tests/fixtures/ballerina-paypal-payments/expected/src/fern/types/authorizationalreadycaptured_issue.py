

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationalreadycapturedIssue(enum.StrEnum):
    AUTHORIZATION_ALREADY_CAPTURED = "AUTHORIZATION_ALREADY_CAPTURED"

    def visit(self, authorization_already_captured: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationalreadycapturedIssue.AUTHORIZATION_ALREADY_CAPTURED:
            return authorization_already_captured()
