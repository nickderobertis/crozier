

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateUserRoleRequestRole(enum.StrEnum):
    """
    The role of the user. Learn more about [user roles](kb/1138/user-roles).
    """

    OWNER = "owner"
    MEMBER = "member"
    ADMIN = "admin"
    IT_ADMIN = "it-admin"
    NETWORK_ADMIN = "network-admin"
    BILLING_ADMIN = "billing-admin"
    AUDITOR = "auditor"

    def visit(
        self,
        owner: typing.Callable[[], T_Result],
        member: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        it_admin: typing.Callable[[], T_Result],
        network_admin: typing.Callable[[], T_Result],
        billing_admin: typing.Callable[[], T_Result],
        auditor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UpdateUserRoleRequestRole.OWNER:
            return owner()
        if self is UpdateUserRoleRequestRole.MEMBER:
            return member()
        if self is UpdateUserRoleRequestRole.ADMIN:
            return admin()
        if self is UpdateUserRoleRequestRole.IT_ADMIN:
            return it_admin()
        if self is UpdateUserRoleRequestRole.NETWORK_ADMIN:
            return network_admin()
        if self is UpdateUserRoleRequestRole.BILLING_ADMIN:
            return billing_admin()
        if self is UpdateUserRoleRequestRole.AUDITOR:
            return auditor()
