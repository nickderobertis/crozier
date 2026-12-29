

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTeamMemberJoinedType(enum.StrEnum):
    TEAM_MEMBER_JOINED = "team.member.joined"

    def visit(self, team_member_joined: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTeamMemberJoinedType.TEAM_MEMBER_JOINED:
            return team_member_joined()
