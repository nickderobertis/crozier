

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementFlowExecutionStatus(enum.StrEnum):
    NOT_LAUNCHED = "NOT_LAUNCHED"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    def visit(
        self,
        not_launched: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is XbSettlementFlowExecutionStatus.NOT_LAUNCHED:
            return not_launched()
        if self is XbSettlementFlowExecutionStatus.PROCESSING:
            return processing()
        if self is XbSettlementFlowExecutionStatus.COMPLETED:
            return completed()
        if self is XbSettlementFlowExecutionStatus.FAILED:
            return failed()
