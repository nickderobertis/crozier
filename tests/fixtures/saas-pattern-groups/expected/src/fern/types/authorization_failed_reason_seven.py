

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonSeven(enum.StrEnum):
    CERTIFICATE_HAS_BEEN_REVOKED = "Certificate has been revoked"

    def visit(self, certificate_has_been_revoked: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonSeven.CERTIFICATE_HAS_BEEN_REVOKED:
            return certificate_has_been_revoked()
