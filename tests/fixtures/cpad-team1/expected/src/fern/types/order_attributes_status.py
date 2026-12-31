

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderAttributesStatus(enum.StrEnum):
    """
    Status of the order.
    """

    PENDING = "pending"
    CANCELED = "canceled"
    SHIPPING = "shipping"
    RECEIVED = "received"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        canceled: typing.Callable[[], T_Result],
        shipping: typing.Callable[[], T_Result],
        received: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrderAttributesStatus.PENDING:
            return pending()
        if self is OrderAttributesStatus.CANCELED:
            return canceled()
        if self is OrderAttributesStatus.SHIPPING:
            return shipping()
        if self is OrderAttributesStatus.RECEIVED:
            return received()
