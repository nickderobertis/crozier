

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsDynamiteSharedSegmentedMembershipCountMembershipState(enum.StrEnum):
    MEMBER_UNKNOWN = "MEMBER_UNKNOWN"
    MEMBER_INVITED = "MEMBER_INVITED"
    MEMBER_JOINED = "MEMBER_JOINED"
    MEMBER_NOT_A_MEMBER = "MEMBER_NOT_A_MEMBER"
    MEMBER_FAILED = "MEMBER_FAILED"

    def visit(
        self,
        member_unknown: typing.Callable[[], T_Result],
        member_invited: typing.Callable[[], T_Result],
        member_joined: typing.Callable[[], T_Result],
        member_not_a_member: typing.Callable[[], T_Result],
        member_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsDynamiteSharedSegmentedMembershipCountMembershipState.MEMBER_UNKNOWN:
            return member_unknown()
        if self is AppsDynamiteSharedSegmentedMembershipCountMembershipState.MEMBER_INVITED:
            return member_invited()
        if self is AppsDynamiteSharedSegmentedMembershipCountMembershipState.MEMBER_JOINED:
            return member_joined()
        if self is AppsDynamiteSharedSegmentedMembershipCountMembershipState.MEMBER_NOT_A_MEMBER:
            return member_not_a_member()
        if self is AppsDynamiteSharedSegmentedMembershipCountMembershipState.MEMBER_FAILED:
            return member_failed()
