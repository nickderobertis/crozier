

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventTeamCreatedType(enum.StrEnum):
    TEAM_CREATED = "team.created"

    def visit(self, team_created: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventTeamCreatedType.TEAM_CREATED:
            return team_created()
