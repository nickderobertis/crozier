

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationalreadycapturedDescription(enum.StrEnum):
    AUTHORIZATION_HAS_PREVIOUSLY_BEEN_CAPTURED = "Authorization has previously been captured."

    def visit(self, authorization_has_previously_been_captured: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationalreadycapturedDescription.AUTHORIZATION_HAS_PREVIOUSLY_BEEN_CAPTURED:
            return authorization_has_previously_been_captured()
