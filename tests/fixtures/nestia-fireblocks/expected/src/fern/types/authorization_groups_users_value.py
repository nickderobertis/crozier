

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationGroupsUsersValue(enum.StrEnum):
    PENDING_AUTHORIZATION = "PENDING_AUTHORIZATION"
    APPROVED = "APPROVED"
    REJECTED = "REJECTED"
    NA = "NA"

    def visit(
        self,
        pending_authorization: typing.Callable[[], T_Result],
        approved: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        na: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AuthorizationGroupsUsersValue.PENDING_AUTHORIZATION:
            return pending_authorization()
        if self is AuthorizationGroupsUsersValue.APPROVED:
            return approved()
        if self is AuthorizationGroupsUsersValue.REJECTED:
            return rejected()
        if self is AuthorizationGroupsUsersValue.NA:
            return na()
