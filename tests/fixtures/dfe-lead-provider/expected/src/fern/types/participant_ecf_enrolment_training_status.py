

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentTrainingStatus(enum.StrEnum):
    """
    The training status of this participant, indicated by a lead provider deferring, withdrawing or resuming a participant's training.
    """

    ACTIVE = "active"
    DEFERRED = "deferred"
    WITHDRAWN = "withdrawn"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        deferred: typing.Callable[[], T_Result],
        withdrawn: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantEcfEnrolmentTrainingStatus.ACTIVE:
            return active()
        if self is ParticipantEcfEnrolmentTrainingStatus.DEFERRED:
            return deferred()
        if self is ParticipantEcfEnrolmentTrainingStatus.WITHDRAWN:
            return withdrawn()
