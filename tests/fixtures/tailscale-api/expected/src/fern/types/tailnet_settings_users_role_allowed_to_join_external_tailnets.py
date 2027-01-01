

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TailnetSettingsUsersRoleAllowedToJoinExternalTailnets(enum.StrEnum):
    """
    Which user roles are allowed to [join external tailnets](/kb/1271/invite-any-user).
    """

    NONE = "none"
    ADMIN = "admin"
    MEMBER = "member"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        member: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TailnetSettingsUsersRoleAllowedToJoinExternalTailnets.NONE:
            return none()
        if self is TailnetSettingsUsersRoleAllowedToJoinExternalTailnets.ADMIN:
            return admin()
        if self is TailnetSettingsUsersRoleAllowedToJoinExternalTailnets.MEMBER:
            return member()
