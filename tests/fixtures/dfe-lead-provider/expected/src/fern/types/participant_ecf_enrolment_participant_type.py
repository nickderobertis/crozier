

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentParticipantType(enum.StrEnum):
    """
    The type of participant this record refers to
    """

    ECT = "ect"
    MENTOR = "mentor"

    def visit(self, ect: typing.Callable[[], T_Result], mentor: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParticipantEcfEnrolmentParticipantType.ECT:
            return ect()
        if self is ParticipantEcfEnrolmentParticipantType.MENTOR:
            return mentor()
