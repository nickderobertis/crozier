

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class HardwareCostReportProtocolId(enum.StrEnum):
    COST_LEDGER_V1 = "cost-ledger-v1"

    def visit(self, cost_ledger_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is HardwareCostReportProtocolId.COST_LEDGER_V1:
            return cost_ledger_v1()
