

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationvoidedDescription(enum.StrEnum):
    A_VOIDED_AUTHORIZATION_CANNOT_BE_CAPTURED_OR_REAUTHORIZED = (
        "A voided authorization cannot be captured or reauthorized. "
    )

    def visit(
        self, a_voided_authorization_cannot_be_captured_or_reauthorized: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AuthorizationvoidedDescription.A_VOIDED_AUTHORIZATION_CANNOT_BE_CAPTURED_OR_REAUTHORIZED:
            return a_voided_authorization_cannot_be_captured_or_reauthorized()
