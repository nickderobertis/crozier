

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonSix(enum.StrEnum):
    CERTIFICATE_IS_INVALID_OR_CORRUPTED = "Certificate is invalid or corrupted"

    def visit(self, certificate_is_invalid_or_corrupted: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonSix.CERTIFICATE_IS_INVALID_OR_CORRUPTED:
            return certificate_is_invalid_or_corrupted()
