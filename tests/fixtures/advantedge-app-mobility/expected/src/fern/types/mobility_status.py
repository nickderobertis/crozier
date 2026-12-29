

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MobilityStatus(enum.StrEnum):
    """
    Indicate the status of the UE mobility
    """

    INTERHOST_MOVEOUT_TRIGGERED = "INTERHOST_MOVEOUT_TRIGGERED"
    INTERHOST_MOVEOUT_COMPLETED = "INTERHOST_MOVEOUT_COMPLETED"
    INTERHOST_MOVEOUT_FAILED = "INTERHOST_MOVEOUT_FAILED"

    def visit(
        self,
        interhost_moveout_triggered: typing.Callable[[], T_Result],
        interhost_moveout_completed: typing.Callable[[], T_Result],
        interhost_moveout_failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MobilityStatus.INTERHOST_MOVEOUT_TRIGGERED:
            return interhost_moveout_triggered()
        if self is MobilityStatus.INTERHOST_MOVEOUT_COMPLETED:
            return interhost_moveout_completed()
        if self is MobilityStatus.INTERHOST_MOVEOUT_FAILED:
            return interhost_moveout_failed()
