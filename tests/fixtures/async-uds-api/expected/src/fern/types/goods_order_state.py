

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsOrderState(enum.StrEnum):
    """
    Order status.
    """

    NEW = "NEW"
    COMPLETED = "COMPLETED"
    DELETED = "DELETED"
    WAITING_PAYMENT = "WAITING_PAYMENT"
    NEED_ACK = "NEED_ACK"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        deleted: typing.Callable[[], T_Result],
        waiting_payment: typing.Callable[[], T_Result],
        need_ack: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodsOrderState.NEW:
            return new()
        if self is GoodsOrderState.COMPLETED:
            return completed()
        if self is GoodsOrderState.DELETED:
            return deleted()
        if self is GoodsOrderState.WAITING_PAYMENT:
            return waiting_payment()
        if self is GoodsOrderState.NEED_ACK:
            return need_ack()
