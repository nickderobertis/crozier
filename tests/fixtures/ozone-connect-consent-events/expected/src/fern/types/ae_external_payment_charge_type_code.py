

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalPaymentChargeTypeCode(enum.StrEnum):
    """
    Charge type, in a coded form.
    """

    VAT = "VAT"
    FEES = "Fees"

    def visit(self, vat: typing.Callable[[], T_Result], fees: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeExternalPaymentChargeTypeCode.VAT:
            return vat()
        if self is AeExternalPaymentChargeTypeCode.FEES:
            return fees()
