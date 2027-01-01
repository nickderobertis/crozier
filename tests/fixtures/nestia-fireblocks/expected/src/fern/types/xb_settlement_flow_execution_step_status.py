

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class XbSettlementFlowExecutionStepStatus(enum.StrEnum):
    NOT_STARTED = "NOT_STARTED"
    PROCESSING = "PROCESSING"
    COMPLETED = "COMPLETED"
    FAILED = "FAILED"

    def visit(
        self,
        not_started: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is XbSettlementFlowExecutionStepStatus.NOT_STARTED:
            return not_started()
        if self is XbSettlementFlowExecutionStepStatus.PROCESSING:
            return processing()
        if self is XbSettlementFlowExecutionStepStatus.COMPLETED:
            return completed()
        if self is XbSettlementFlowExecutionStepStatus.FAILED:
            return failed()
