

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateMissionRequestDefaultRole(enum.StrEnum):
    MISSION_OWNER = "MISSION_OWNER"
    MISSION_SUBSCRIBER = "MISSION_SUBSCRIBER"
    MISSION_READONLY_SUBSCRIBER = "MISSION_READONLY_SUBSCRIBER"

    def visit(
        self,
        mission_owner: typing.Callable[[], T_Result],
        mission_subscriber: typing.Callable[[], T_Result],
        mission_readonly_subscriber: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateMissionRequestDefaultRole.MISSION_OWNER:
            return mission_owner()
        if self is CreateMissionRequestDefaultRole.MISSION_SUBSCRIBER:
            return mission_subscriber()
        if self is CreateMissionRequestDefaultRole.MISSION_READONLY_SUBSCRIBER:
            return mission_readonly_subscriber()
