

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantResumeRequestDataType(enum.StrEnum):
    PARTICIPANT_RESUME = "participant-resume"

    def visit(self, participant_resume: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantResumeRequestDataType.PARTICIPANT_RESUME:
            return participant_resume()
