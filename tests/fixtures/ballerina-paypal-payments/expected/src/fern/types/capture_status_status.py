

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CaptureStatusStatus(enum.StrEnum):
    """
    The status of the captured payment.
    """

    COMPLETED = "COMPLETED"
    DECLINED = "DECLINED"
    PARTIALLY_REFUNDED = "PARTIALLY_REFUNDED"
    PENDING = "PENDING"
    REFUNDED = "REFUNDED"
    FAILED = "FAILED"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        partially_refunded: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        refunded: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CaptureStatusStatus.COMPLETED:
            return completed()
        if self is CaptureStatusStatus.DECLINED:
            return declined()
        if self is CaptureStatusStatus.PARTIALLY_REFUNDED:
            return partially_refunded()
        if self is CaptureStatusStatus.PENDING:
            return pending()
        if self is CaptureStatusStatus.REFUNDED:
            return refunded()
        if self is CaptureStatusStatus.FAILED:
            return failed()
