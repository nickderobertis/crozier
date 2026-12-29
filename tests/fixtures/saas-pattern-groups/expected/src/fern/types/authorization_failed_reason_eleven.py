

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonEleven(enum.StrEnum):
    USER_ACCOUNT_IS_LOCKED = "User account is locked"

    def visit(self, user_account_is_locked: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonEleven.USER_ACCOUNT_IS_LOCKED:
            return user_account_is_locked()
