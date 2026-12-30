

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderType(enum.StrEnum):
    """
    The type of the order.
    """

    LMT = "lmt"
    IOC = "ioc"
    POST = "post"
    LIQUIDATION = "liquidation"
    ASSIGNMENT = "assignment"
    STP = "stp"
    UNWIND = "unwind"
    BLOCK = "block"

    def visit(
        self,
        lmt: typing.Callable[[], T_Result],
        ioc: typing.Callable[[], T_Result],
        post: typing.Callable[[], T_Result],
        liquidation: typing.Callable[[], T_Result],
        assignment: typing.Callable[[], T_Result],
        stp: typing.Callable[[], T_Result],
        unwind: typing.Callable[[], T_Result],
        block: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrderType.LMT:
            return lmt()
        if self is OrderType.IOC:
            return ioc()
        if self is OrderType.POST:
            return post()
        if self is OrderType.LIQUIDATION:
            return liquidation()
        if self is OrderType.ASSIGNMENT:
            return assignment()
        if self is OrderType.STP:
            return stp()
        if self is OrderType.UNWIND:
            return unwind()
        if self is OrderType.BLOCK:
            return block()
