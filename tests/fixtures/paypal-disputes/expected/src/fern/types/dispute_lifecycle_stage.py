

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeLifecycleStage(enum.StrEnum):
    """
    The stage in the dispute lifecycle.
    """

    INQUIRY = "INQUIRY"
    CHARGEBACK = "CHARGEBACK"
    PRE_ARBITRATION = "PRE_ARBITRATION"
    ARBITRATION = "ARBITRATION"

    def visit(
        self,
        inquiry: typing.Callable[[], T_Result],
        chargeback: typing.Callable[[], T_Result],
        pre_arbitration: typing.Callable[[], T_Result],
        arbitration: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeLifecycleStage.INQUIRY:
            return inquiry()
        if self is DisputeLifecycleStage.CHARGEBACK:
            return chargeback()
        if self is DisputeLifecycleStage.PRE_ARBITRATION:
            return pre_arbitration()
        if self is DisputeLifecycleStage.ARBITRATION:
            return arbitration()
