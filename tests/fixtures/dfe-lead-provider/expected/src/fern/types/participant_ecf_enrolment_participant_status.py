

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantEcfEnrolmentParticipantStatus(enum.StrEnum):
    """
    Indicates if a participant has started at a school yet or a school or lead provider has reported they have stopped training.
    """

    ACTIVE = "active"
    JOINING = "joining"
    LEAVING = "leaving"
    LEFT = "left"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        joining: typing.Callable[[], T_Result],
        leaving: typing.Callable[[], T_Result],
        left: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantEcfEnrolmentParticipantStatus.ACTIVE:
            return active()
        if self is ParticipantEcfEnrolmentParticipantStatus.JOINING:
            return joining()
        if self is ParticipantEcfEnrolmentParticipantStatus.LEAVING:
            return leaving()
        if self is ParticipantEcfEnrolmentParticipantStatus.LEFT:
            return left()
