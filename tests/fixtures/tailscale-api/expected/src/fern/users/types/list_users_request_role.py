

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListUsersRequestRole(enum.StrEnum):
    OWNER = "owner"
    MEMBER = "member"
    ADMIN = "admin"
    IT_ADMIN = "it-admin"
    NETWORK_ADMIN = "network-admin"
    BILLING_ADMIN = "billing-admin"
    AUDITOR = "auditor"
    ALL = "all"

    def visit(
        self,
        owner: typing.Callable[[], T_Result],
        member: typing.Callable[[], T_Result],
        admin: typing.Callable[[], T_Result],
        it_admin: typing.Callable[[], T_Result],
        network_admin: typing.Callable[[], T_Result],
        billing_admin: typing.Callable[[], T_Result],
        auditor: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListUsersRequestRole.OWNER:
            return owner()
        if self is ListUsersRequestRole.MEMBER:
            return member()
        if self is ListUsersRequestRole.ADMIN:
            return admin()
        if self is ListUsersRequestRole.IT_ADMIN:
            return it_admin()
        if self is ListUsersRequestRole.NETWORK_ADMIN:
            return network_admin()
        if self is ListUsersRequestRole.BILLING_ADMIN:
            return billing_admin()
        if self is ListUsersRequestRole.AUDITOR:
            return auditor()
        if self is ListUsersRequestRole.ALL:
            return all_()
