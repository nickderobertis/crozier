

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SendOrderRequestOrderType(enum.StrEnum):
    """
    The type of order.
    """

    LMT = "lmt"
    POST = "post"
    IOC = "ioc"
    MKT = "mkt"
    STP = "stp"
    TAKE_PROFIT = "take_profit"
    TRAILING_STOP = "trailing_stop"

    def visit(
        self,
        lmt: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        ioc: typing.Callable[[], T_Result],
        mkt: typing.Callable[[], T_Result],
        stp: typing.Callable[[], T_Result],
        take_profit: typing.Callable[[], T_Result],
        trailing_stop: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SendOrderRequestOrderType.LMT:
            return lmt()
        if self is SendOrderRequestOrderType.POST:
            return post()
        if self is SendOrderRequestOrderType.IOC:
            return ioc()
        if self is SendOrderRequestOrderType.MKT:
            return mkt()
        if self is SendOrderRequestOrderType.STP:
            return stp()
        if self is SendOrderRequestOrderType.TAKE_PROFIT:
            return take_profit()
        if self is SendOrderRequestOrderType.TRAILING_STOP:
            return trailing_stop()
