

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonTen(enum.StrEnum):
    USER_ACCOUNT_IS_DISABLED = "User account is disabled"

    def visit(self, user_account_is_disabled: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonTen.USER_ACCOUNT_IS_DISABLED:
            return user_account_is_disabled()
