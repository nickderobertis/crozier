

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OnlinePayment(enum.StrEnum):
    EMPTY = ""
    BARION = "Barion"
    SIMPLE_PAY = "SimplePay"
    NO = "no"

    def visit(
        self,
        empty: typing.Callable[[], T_Result],
        barion: typing.Callable[[], T_Result],
        simple_pay: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OnlinePayment.EMPTY:
            return empty()
        if self is OnlinePayment.BARION:
            return barion()
        if self is OnlinePayment.SIMPLE_PAY:
            return simple_pay()
        if self is OnlinePayment.NO:
            return no()
