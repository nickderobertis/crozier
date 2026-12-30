

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonFour(enum.StrEnum):
    CERTIFICATE_FOR_TOKEN_VALIDATION_NOT_FOUND = "Certificate for token validation not found"

    def visit(self, certificate_for_token_validation_not_found: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonFour.CERTIFICATE_FOR_TOKEN_VALIDATION_NOT_FOUND:
            return certificate_for_token_validation_not_found()
