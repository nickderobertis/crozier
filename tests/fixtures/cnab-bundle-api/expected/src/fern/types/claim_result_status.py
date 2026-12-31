

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ClaimResultStatus(enum.StrEnum):
    """
    The status of the operation
    """

    CANCELED = "canceled"
    FAILED = "failed"
    SUCCEEDED = "succeeded"
    PENDING = "pending"
    RUNNING = "running"
    UNKNOWN = "unknown"

    def visit(
        self,
        canceled: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        succeeded: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        running: typing.Callable[[], T_Result],
        unknown: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ClaimResultStatus.CANCELED:
            return canceled()
        if self is ClaimResultStatus.FAILED:
            return failed()
        if self is ClaimResultStatus.SUCCEEDED:
            return succeeded()
        if self is ClaimResultStatus.PENDING:
            return pending()
        if self is ClaimResultStatus.RUNNING:
            return running()
        if self is ClaimResultStatus.UNKNOWN:
            return unknown()
