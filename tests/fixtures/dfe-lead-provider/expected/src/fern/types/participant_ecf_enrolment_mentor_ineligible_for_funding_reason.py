

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentMentorIneligibleForFundingReason(enum.StrEnum):
    """
    The reason why funding for a mentor's training has ended
    """

    COMPLETED_DECLARATION_RECEIVED = "completed_declaration_received"
    COMPLETED_DURING_EARLY_ROLL_OUT = "completed_during_early_roll_out"
    STARTED_NOT_COMPLETED = "started_not_completed"

    def visit(
        self,
        completed_declaration_received: typing.Callable[[], T_Result],
        completed_during_early_roll_out: typing.Callable[[], T_Result],
        started_not_completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantEcfEnrolmentMentorIneligibleForFundingReason.COMPLETED_DECLARATION_RECEIVED:
            return completed_declaration_received()
        if self is ParticipantEcfEnrolmentMentorIneligibleForFundingReason.COMPLETED_DURING_EARLY_ROLL_OUT:
            return completed_during_early_roll_out()
        if self is ParticipantEcfEnrolmentMentorIneligibleForFundingReason.STARTED_NOT_COMPLETED:
            return started_not_completed()
