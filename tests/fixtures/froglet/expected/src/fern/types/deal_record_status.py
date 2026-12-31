

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DealRecordStatus(enum.StrEnum):
    ACCEPTED = "accepted"
    PAYMENT_PENDING = "payment_pending"
    RUNNING = "running"
    RESULT_READY = "result_ready"
    SETTLEMENT_PENDING = "settlement_pending"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    REJECTED = "rejected"

    def visit(
        self,
        accepted: typing.Callable[[], T_Result],
        payment_pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        result_ready: typing.Callable[[], T_Result],
        settlement_pending: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DealRecordStatus.ACCEPTED:
            return accepted()
        if self is DealRecordStatus.PAYMENT_PENDING:
            return payment_pending()
        if self is DealRecordStatus.RUNNING:
            return running()
        if self is DealRecordStatus.RESULT_READY:
            return result_ready()
        if self is DealRecordStatus.SETTLEMENT_PENDING:
            return settlement_pending()
        if self is DealRecordStatus.SUCCEEDED:
            return succeeded()
        if self is DealRecordStatus.FAILED:
            return failed()
        if self is DealRecordStatus.REJECTED:
            return rejected()
