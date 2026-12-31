

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ScheduledBillingSource(enum.StrEnum):
    """
    Source system where billing data is collected
    """

    CONTRACT = "CONTRACT"
    OPENE = "OPENE"

    def visit(self, contract: typing.Callable[[], T_Result], opene: typing.Callable[[], T_Result]) -> T_Result:
        if self is ScheduledBillingSource.CONTRACT:
            return contract()
        if self is ScheduledBillingSource.OPENE:
            return opene()
