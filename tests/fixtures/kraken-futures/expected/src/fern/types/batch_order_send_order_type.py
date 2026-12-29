

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchOrderSendOrderType(enum.StrEnum):
    """
    Type of the order.
    """

    LMT = "lmt"
    IOC = "ioc"
    POST = "post"
    STP = "stp"
    TAKE_PROFIT = "take_profit"
    TRAILING_STOP = "trailing_stop"

    def visit(
        self,
        lmt: typing.Callable[[], T_Result],
        ioc: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        stp: typing.Callable[[], T_Result],
        take_profit: typing.Callable[[], T_Result],
        trailing_stop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchOrderSendOrderType.LMT:
            return lmt()
        if self is BatchOrderSendOrderType.IOC:
            return ioc()
        if self is BatchOrderSendOrderType.POST:
            return post()
        if self is BatchOrderSendOrderType.STP:
            return stp()
        if self is BatchOrderSendOrderType.TAKE_PROFIT:
            return take_profit()
        if self is BatchOrderSendOrderType.TRAILING_STOP:
            return trailing_stop()
