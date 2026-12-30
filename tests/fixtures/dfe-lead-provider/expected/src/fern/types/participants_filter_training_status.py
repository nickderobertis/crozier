

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParticipantsFilterTrainingStatus(enum.StrEnum):
    """
    Return participants with the specified training status
    """

    WITHDRAWN = "withdrawn"
    DEFERRED = "deferred"
    ACTIVE = "active"

    def visit(
        self,
        withdrawn: typing.Callable[[], T_Result],
        deferred: typing.Callable[[], T_Result],
        active: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ParticipantsFilterTrainingStatus.WITHDRAWN:
            return withdrawn()
        if self is ParticipantsFilterTrainingStatus.DEFERRED:
            return deferred()
        if self is ParticipantsFilterTrainingStatus.ACTIVE:
            return active()
