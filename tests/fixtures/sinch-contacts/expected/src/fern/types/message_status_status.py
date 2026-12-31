

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageStatusStatus(enum.StrEnum):
    """
    Initial status of the message.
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
        if self is MessageStatusStatus.QUEUED:
            return queued()
        if self is MessageStatusStatus.DELIVERED:
            return delivered()
        if self is MessageStatusStatus.FAILED:
            return failed()
