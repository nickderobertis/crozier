

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonFive(enum.StrEnum):
    CERTIFICATE_HAS_EXPIRED = "Certificate has expired"

    def visit(self, certificate_has_expired: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonFive.CERTIFICATE_HAS_EXPIRED:
            return certificate_has_expired()
