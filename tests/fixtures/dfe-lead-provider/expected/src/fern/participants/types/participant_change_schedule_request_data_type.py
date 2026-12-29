

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantChangeScheduleRequestDataType(enum.StrEnum):
    PARTICIPANT_CHANGE_SCHEDULE = "participant-change-schedule"

    def visit(self, participant_change_schedule: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantChangeScheduleRequestDataType.PARTICIPANT_CHANGE_SCHEDULE:
            return participant_change_schedule()
