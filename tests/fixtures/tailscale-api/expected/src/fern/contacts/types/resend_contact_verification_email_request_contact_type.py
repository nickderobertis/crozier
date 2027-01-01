

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ResendContactVerificationEmailRequestContactType(enum.StrEnum):
    ACCOUNT = "account"
    SUPPORT = "support"
    SECURITY = "security"

    def visit(
        self,
        account: typing.Callable[[], T_Result],
        support: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResendContactVerificationEmailRequestContactType.ACCOUNT:
            return account()
        if self is ResendContactVerificationEmailRequestContactType.SUPPORT:
            return support()
        if self is ResendContactVerificationEmailRequestContactType.SECURITY:
            return security()
