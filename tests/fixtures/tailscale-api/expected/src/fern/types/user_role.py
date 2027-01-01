

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UserRole(enum.StrEnum):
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
        if self is UserRole.OWNER:
            return owner()
        if self is UserRole.MEMBER:
            return member()
        if self is UserRole.ADMIN:
            return admin()
        if self is UserRole.IT_ADMIN:
            return it_admin()
        if self is UserRole.NETWORK_ADMIN:
            return network_admin()
        if self is UserRole.BILLING_ADMIN:
            return billing_admin()
        if self is UserRole.AUDITOR:
            return auditor()
