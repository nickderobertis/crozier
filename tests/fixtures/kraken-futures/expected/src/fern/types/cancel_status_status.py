

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CancelStatusStatus(enum.StrEnum):
    """
    The status of the order cancellation.
    """

    NO_ORDERS_TO_CANCEL = "noOrdersToCancel"
    CANCELLED = "cancelled"

    def visit(
        self, no_orders_to_cancel: typing.Callable[[], T_Result], cancelled: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is CancelStatusStatus.NO_ORDERS_TO_CANCEL:
            return no_orders_to_cancel()
        if self is CancelStatusStatus.CANCELLED:
            return cancelled()
