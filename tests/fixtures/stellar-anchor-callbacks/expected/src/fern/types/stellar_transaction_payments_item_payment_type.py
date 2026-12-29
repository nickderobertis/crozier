

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StellarTransactionPaymentsItemPaymentType(enum.StrEnum):
    """
    The type of payment in the Stellar Network.
    """

    PAYMENT = "payment"
    PATH_PAYMENT = "path_payment"

    def visit(self, payment: typing.Callable[[], T_Result], path_payment: typing.Callable[[], T_Result]) -> T_Result:
        if self is StellarTransactionPaymentsItemPaymentType.PAYMENT:
            return payment()
        if self is StellarTransactionPaymentsItemPaymentType.PATH_PAYMENT:
            return path_payment()
