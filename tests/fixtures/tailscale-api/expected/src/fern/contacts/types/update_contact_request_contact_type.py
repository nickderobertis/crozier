

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateContactRequestContactType(enum.StrEnum):
    ACCOUNT = "account"
    SUPPORT = "support"
    SECURITY = "security"

    def visit(
        self,
        account: typing.Callable[[], T_Result],
        support: typing.Callable[[], T_Result],
        security: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateContactRequestContactType.ACCOUNT:
            return account()
        if self is UpdateContactRequestContactType.SUPPORT:
            return support()
        if self is UpdateContactRequestContactType.SECURITY:
            return security()
