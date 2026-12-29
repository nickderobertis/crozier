

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RejectEventReason(enum.StrEnum):
    """
    The rejection reason for the order.
    """

    POST_WOULD_EXECUTE = "postWouldExecute"
    IOC_WOULD_NOT_EXECUTE = "iocWouldNotExecute"
    WOULD_NOT_REDUCE_POSITION = "wouldNotReducePosition"
    ORDER_FOR_EDIT_NOT_FOUND = "orderForEditNotFound"

    def visit(
        self,
        post_would_execute: typing.Callable[[], T_Result],
        ioc_would_not_execute: typing.Callable[[], T_Result],
        would_not_reduce_position: typing.Callable[[], T_Result],
        order_for_edit_not_found: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RejectEventReason.POST_WOULD_EXECUTE:
            return post_would_execute()
        if self is RejectEventReason.IOC_WOULD_NOT_EXECUTE:
            return ioc_would_not_execute()
        if self is RejectEventReason.WOULD_NOT_REDUCE_POSITION:
            return would_not_reduce_position()
        if self is RejectEventReason.ORDER_FOR_EDIT_NOT_FOUND:
            return order_for_edit_not_found()
