

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostGoodsOrdersIdChangeStatusRequestOrderStatus(enum.StrEnum):
    """
    Order processing status.
    """

    WAITING_PAYMENT = "WAITING_PAYMENT"
    ACCEPTED = "ACCEPTED"
    READY = "READY"

    def visit(
        self,
        waiting_payment: typing.Callable[[], T_Result],
        accepted: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PostGoodsOrdersIdChangeStatusRequestOrderStatus.WAITING_PAYMENT:
            return waiting_payment()
        if self is PostGoodsOrdersIdChangeStatusRequestOrderStatus.ACCEPTED:
            return accepted()
        if self is PostGoodsOrdersIdChangeStatusRequestOrderStatus.READY:
            return ready()
