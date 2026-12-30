

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListChargesRequestStatus(enum.StrEnum):
    PENDING = "pending"
    PROCESSING = "processing"
    SUCCEEDED = "succeeded"
    FAILED = "failed"
    CANCELED = "canceled"
    DISPUTED = "disputed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        disputed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ListChargesRequestStatus.PENDING:
            return pending()
        if self is ListChargesRequestStatus.PROCESSING:
            return processing()
        if self is ListChargesRequestStatus.SUCCEEDED:
            return succeeded()
        if self is ListChargesRequestStatus.FAILED:
            return failed()
        if self is ListChargesRequestStatus.CANCELED:
            return canceled()
        if self is ListChargesRequestStatus.DISPUTED:
            return disputed()
