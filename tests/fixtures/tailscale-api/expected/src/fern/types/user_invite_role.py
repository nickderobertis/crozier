

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserInviteRole(enum.StrEnum):
    """
    The tailnet user role to assign to the invited user upon accepting the invite.
    """

    MEMBER = "member"
    ADMIN = "admin"
    IT_ADMIN = "it-admin"
    NETWORK_ADMIN = "network-admin"
    BILLING_ADMIN = "billing-admin"
    AUDITOR = "auditor"

    def visit(
        self,
        member: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        it_admin: typing.Callable[[], T_Result],
        network_admin: typing.Callable[[], T_Result],
        billing_admin: typing.Callable[[], T_Result],
        auditor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UserInviteRole.MEMBER:
            return member()
        if self is UserInviteRole.ADMIN:
            return admin()
        if self is UserInviteRole.IT_ADMIN:
            return it_admin()
        if self is UserInviteRole.NETWORK_ADMIN:
            return network_admin()
        if self is UserInviteRole.BILLING_ADMIN:
            return billing_admin()
        if self is UserInviteRole.AUDITOR:
            return auditor()
