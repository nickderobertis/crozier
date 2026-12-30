

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SignalDeliveryFailureItemStatus(enum.StrEnum):
    FAILED = "failed"
    UNKNOWN_AFTER_SEND = "unknown_after_send"

    def visit(
        self, failed: typing.Callable[[], T_Result], unknown_after_send: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SignalDeliveryFailureItemStatus.FAILED:
            return failed()
        if self is SignalDeliveryFailureItemStatus.UNKNOWN_AFTER_SEND:
            return unknown_after_send()
