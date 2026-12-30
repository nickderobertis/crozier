

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentDeferralReason(enum.StrEnum):
    """
    The reason a participant was deferred
    """

    BEREAVEMENT = "bereavement"
    LONG_TERM_SICKNESS = "long-term-sickness"
    PARENTAL_LEAVE = "parental-leave"
    CAREER_BREAK = "career-break"
    OTHER = "other"

    def visit(
        self,
        bereavement: typing.Callable[[], T_Result],
        long_term_sickness: typing.Callable[[], T_Result],
        parental_leave: typing.Callable[[], T_Result],
        career_break: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantEcfEnrolmentDeferralReason.BEREAVEMENT:
            return bereavement()
        if self is ParticipantEcfEnrolmentDeferralReason.LONG_TERM_SICKNESS:
            return long_term_sickness()
        if self is ParticipantEcfEnrolmentDeferralReason.PARENTAL_LEAVE:
            return parental_leave()
        if self is ParticipantEcfEnrolmentDeferralReason.CAREER_BREAK:
            return career_break()
        if self is ParticipantEcfEnrolmentDeferralReason.OTHER:
            return other()
