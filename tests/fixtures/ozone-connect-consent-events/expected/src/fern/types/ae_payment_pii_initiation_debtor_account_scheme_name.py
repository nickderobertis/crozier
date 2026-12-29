

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AePaymentPiiInitiationDebtorAccountSchemeName(enum.StrEnum):
    """
    Name of the identification scheme, in a coded form as published in an external list.
    """

    IBAN = "IBAN"

    def visit(self, iban: typing.Callable[[], T_Result]) -> T_Result:
        if self is AePaymentPiiInitiationDebtorAccountSchemeName.IBAN:
            return iban()
