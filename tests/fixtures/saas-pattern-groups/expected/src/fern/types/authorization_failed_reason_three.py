

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonThree(enum.StrEnum):
    TOKEN_SIGNATURE_VERIFICATION_FAILED = "Token signature verification failed"

    def visit(self, token_signature_verification_failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonThree.TOKEN_SIGNATURE_VERIFICATION_FAILED:
            return token_signature_verification_failed()
