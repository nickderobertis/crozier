

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostAdminUsersRequestTier(enum.StrEnum):
    FREE = "free"
    PRO = "pro"
    UNLIMITED = "unlimited"

    def visit(
        self,
        free: typing.Callable[[], T_Result],
        pro: typing.Callable[[], T_Result],
        unlimited: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostAdminUsersRequestTier.FREE:
            return free()
        if self is PostAdminUsersRequestTier.PRO:
            return pro()
        if self is PostAdminUsersRequestTier.UNLIMITED:
            return unlimited()
