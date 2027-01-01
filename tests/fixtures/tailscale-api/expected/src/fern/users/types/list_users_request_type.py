

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListUsersRequestType(enum.StrEnum):
    MEMBER = "member"
    SHARED = "shared"
    ALL = "all"

    def visit(
        self,
        member: typing.Callable[[], T_Result],
        shared: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListUsersRequestType.MEMBER:
            return member()
        if self is ListUsersRequestType.SHARED:
            return shared()
        if self is ListUsersRequestType.ALL:
            return all_()
