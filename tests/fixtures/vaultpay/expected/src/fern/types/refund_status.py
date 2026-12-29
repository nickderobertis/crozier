

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RefundStatus(enum.StrEnum):
    PENDING = "pending"
    PROCESSING = "processing"
    SUCCEEDED = "succeeded"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RefundStatus.PENDING:
            return pending()
        if self is RefundStatus.PROCESSING:
            return processing()
        if self is RefundStatus.SUCCEEDED:
            return succeeded()
        if self is RefundStatus.FAILED:
            return failed()
