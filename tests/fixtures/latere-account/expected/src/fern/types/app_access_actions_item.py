

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppAccessActionsItem(enum.StrEnum):
    INVITE = "invite"
    REVOKE = "revoke"
    SET_PASSWORD = "set_password"

    def visit(
        self,
        invite: typing.Callable[[], T_Result],
        revoke: typing.Callable[[], T_Result],
        set_password: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppAccessActionsItem.INVITE:
            return invite()
        if self is AppAccessActionsItem.REVOKE:
            return revoke()
        if self is AppAccessActionsItem.SET_PASSWORD:
            return set_password()
