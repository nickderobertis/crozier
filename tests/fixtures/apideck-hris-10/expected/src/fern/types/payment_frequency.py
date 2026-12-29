

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentFrequency(enum.StrEnum):
    """
    Frequency of employee compensation.
    """

    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"
    PRO_RATA = "pro-rata"
    OTHER = "other"

    def visit(
        self,
        weekly: typing.Callable[[], T_Result],
        biweekly: typing.Callable[[], T_Result],
        monthly: typing.Callable[[], T_Result],
        pro_rata: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentFrequency.WEEKLY:
            return weekly()
        if self is PaymentFrequency.BIWEEKLY:
            return biweekly()
        if self is PaymentFrequency.MONTHLY:
            return monthly()
        if self is PaymentFrequency.PRO_RATA:
            return pro_rata()
        if self is PaymentFrequency.OTHER:
            return other()
