

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SettlementV1Permission(enum.StrEnum):
    """
    Permission a custom role can grant. The owner role holds all permissions implicitly.
    """

    PERMISSION_UNSPECIFIED = "PERMISSION_UNSPECIFIED"
    PERMISSION_INVITE_MEMBER = "PERMISSION_INVITE_MEMBER"
    PERMISSION_REVIEW_JOIN_REQUEST = "PERMISSION_REVIEW_JOIN_REQUEST"

    def visit(
        self,
        permission_unspecified: typing.Callable[[], T_Result],
        permission_invite_member: typing.Callable[[], T_Result],
        permission_review_join_request: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SettlementV1Permission.PERMISSION_UNSPECIFIED:
            return permission_unspecified()
        if self is SettlementV1Permission.PERMISSION_INVITE_MEMBER:
            return permission_invite_member()
        if self is SettlementV1Permission.PERMISSION_REVIEW_JOIN_REQUEST:
            return permission_review_join_request()
