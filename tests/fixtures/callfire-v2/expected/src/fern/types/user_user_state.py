

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserUserState(enum.StrEnum):
    """
    ~
    """

    ACTIVE = "ACTIVE"
    NEW_AUTH_INVITE = "NEW_AUTH_INVITE"
    NEW_USER_INVITE = "NEW_USER_INVITE"
    EXISTING_USER_INVITE = "EXISTING_USER_INVITE"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        new_auth_invite: typing.Callable[[], T_Result],
        new_user_invite: typing.Callable[[], T_Result],
        existing_user_invite: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserUserState.ACTIVE:
            return active()
        if self is UserUserState.NEW_AUTH_INVITE:
            return new_auth_invite()
        if self is UserUserState.NEW_USER_INVITE:
            return new_user_invite()
        if self is UserUserState.EXISTING_USER_INVITE:
            return existing_user_invite()
