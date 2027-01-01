

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateUserInvitesRequestBodyItemRole(enum.StrEnum):
    """
    Optionally specifies a user role to assign the invited user.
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
        if self is CreateUserInvitesRequestBodyItemRole.MEMBER:
            return member()
        if self is CreateUserInvitesRequestBodyItemRole.ADMIN:
            return admin()
        if self is CreateUserInvitesRequestBodyItemRole.IT_ADMIN:
            return it_admin()
        if self is CreateUserInvitesRequestBodyItemRole.NETWORK_ADMIN:
            return network_admin()
        if self is CreateUserInvitesRequestBodyItemRole.BILLING_ADMIN:
            return billing_admin()
        if self is CreateUserInvitesRequestBodyItemRole.AUDITOR:
            return auditor()
