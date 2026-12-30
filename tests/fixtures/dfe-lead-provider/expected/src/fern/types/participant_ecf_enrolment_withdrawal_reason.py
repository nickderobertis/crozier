

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentWithdrawalReason(enum.StrEnum):
    """
    The reason a participant was withdrawn
    """

    LEFT_TEACHING_PROFESSION = "left-teaching-profession"
    MOVED_SCHOOL = "moved-school"
    MENTOR_NO_LONGER_BEING_MENTOR = "mentor-no-longer-being-mentor"
    SWITCHED_TO_SCHOOL_LED = "switched-to-school-led"
    CHANGED_LEAD_PROVIDER = "changed-lead-provider"
    OTHER = "other"

    def visit(
        self,
        left_teaching_profession: typing.Callable[[], T_Result],
        moved_school: typing.Callable[[], T_Result],
        mentor_no_longer_being_mentor: typing.Callable[[], T_Result],
        switched_to_school_led: typing.Callable[[], T_Result],
        changed_lead_provider: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantEcfEnrolmentWithdrawalReason.LEFT_TEACHING_PROFESSION:
            return left_teaching_profession()
        if self is ParticipantEcfEnrolmentWithdrawalReason.MOVED_SCHOOL:
            return moved_school()
        if self is ParticipantEcfEnrolmentWithdrawalReason.MENTOR_NO_LONGER_BEING_MENTOR:
            return mentor_no_longer_being_mentor()
        if self is ParticipantEcfEnrolmentWithdrawalReason.SWITCHED_TO_SCHOOL_LED:
            return switched_to_school_led()
        if self is ParticipantEcfEnrolmentWithdrawalReason.CHANGED_LEAD_PROVIDER:
            return changed_lead_provider()
        if self is ParticipantEcfEnrolmentWithdrawalReason.OTHER:
            return other()
