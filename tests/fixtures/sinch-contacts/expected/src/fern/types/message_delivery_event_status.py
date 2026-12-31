

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageDeliveryEventStatus(enum.StrEnum):
    """
    The delivery status of the message.
    """

    QUEUED = "queued"
    DELIVERED = "delivered"
    FAILED = "failed"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        delivered: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MessageDeliveryEventStatus.QUEUED:
            return queued()
        if self is MessageDeliveryEventStatus.DELIVERED:
            return delivered()
        if self is MessageDeliveryEventStatus.FAILED:
            return failed()
