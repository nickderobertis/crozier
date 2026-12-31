

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProcessorResponsePaymentAdviceCode(enum.StrEnum):
    """
    The declined payment transactions might have payment advice codes. The card networks, like Visa and Mastercard, return payment advice codes.
    """

    ONE = "01"
    TWO = "02"
    THREE = "03"
    TWENTY_ONE = "21"

    def visit(
        self,
        one: typing.Callable[[], T_Result],
        two: typing.Callable[[], T_Result],
        three: typing.Callable[[], T_Result],
        twenty_one: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProcessorResponsePaymentAdviceCode.ONE:
            return one()
        if self is ProcessorResponsePaymentAdviceCode.TWO:
            return two()
        if self is ProcessorResponsePaymentAdviceCode.THREE:
            return three()
        if self is ProcessorResponsePaymentAdviceCode.TWENTY_ONE:
            return twenty_one()
