

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationStatus(enum.StrEnum):
    """
    Attempt outcome. REVERTED carries the decoded on-chain reason; FAILED is a transport or validation failure; PARTIAL is reserved for future per-leg settlement outcomes.
    """

    SUCCEEDED = "SUCCEEDED"
    REVERTED = "REVERTED"
    FAILED = "FAILED"
    PARTIAL = "PARTIAL"

    def visit(
        self,
        succeeded: typing.Callable[[], T_Result],
        reverted: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OperationStatus.SUCCEEDED:
            return succeeded()
        if self is OperationStatus.REVERTED:
            return reverted()
        if self is OperationStatus.FAILED:
            return failed()
        if self is OperationStatus.PARTIAL:
            return partial()
