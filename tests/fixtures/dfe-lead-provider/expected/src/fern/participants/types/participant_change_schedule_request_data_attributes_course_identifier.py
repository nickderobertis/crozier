

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantChangeScheduleRequestDataAttributesCourseIdentifier(enum.StrEnum):
    """
    The type of course the participant is enrolled in
    """

    ECF_MENTOR = "ecf-mentor"
    ECF_INDUCTION = "ecf-induction"

    def visit(
        self, ecf_mentor: typing.Callable[[], T_Result], ecf_induction: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ParticipantChangeScheduleRequestDataAttributesCourseIdentifier.ECF_MENTOR:
            return ecf_mentor()
        if self is ParticipantChangeScheduleRequestDataAttributesCourseIdentifier.ECF_INDUCTION:
            return ecf_induction()
