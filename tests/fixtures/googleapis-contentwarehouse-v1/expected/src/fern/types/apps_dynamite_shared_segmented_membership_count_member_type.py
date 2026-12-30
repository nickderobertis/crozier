

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsDynamiteSharedSegmentedMembershipCountMemberType(enum.StrEnum):
    MEMBER_TYPE_UNSPECIFIED = "MEMBER_TYPE_UNSPECIFIED"
    HUMAN_USER = "HUMAN_USER"
    ROSTER_MEMBER = "ROSTER_MEMBER"

    def visit(
        self,
        member_type_unspecified: typing.Callable[[], T_Result],
        human_user: typing.Callable[[], T_Result],
        roster_member: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsDynamiteSharedSegmentedMembershipCountMemberType.MEMBER_TYPE_UNSPECIFIED:
            return member_type_unspecified()
        if self is AppsDynamiteSharedSegmentedMembershipCountMemberType.HUMAN_USER:
            return human_user()
        if self is AppsDynamiteSharedSegmentedMembershipCountMemberType.ROSTER_MEMBER:
            return roster_member()
