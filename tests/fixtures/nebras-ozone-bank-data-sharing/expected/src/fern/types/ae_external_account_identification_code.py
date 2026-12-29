

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalAccountIdentificationCode(enum.StrEnum):
    """
    Name of the identification scheme for the account. Encoded with allowable values published in an external list.
    """

    IBAN = "IBAN"
    ACCOUNT_NUMBER = "AccountNumber"
    MASKED_PAN = "MaskedPAN"
    MORTGAGE_REFERENCE = "MortgageReference"
    FINANCE_REFERENCE = "FinanceReference"

    def visit(
        self,
        iban: typing.Callable[[], T_Result],
        account_number: typing.Callable[[], T_Result],
        masked_pan: typing.Callable[[], T_Result],
        mortgage_reference: typing.Callable[[], T_Result],
        finance_reference: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeExternalAccountIdentificationCode.IBAN:
            return iban()
        if self is AeExternalAccountIdentificationCode.ACCOUNT_NUMBER:
            return account_number()
        if self is AeExternalAccountIdentificationCode.MASKED_PAN:
            return masked_pan()
        if self is AeExternalAccountIdentificationCode.MORTGAGE_REFERENCE:
            return mortgage_reference()
        if self is AeExternalAccountIdentificationCode.FINANCE_REFERENCE:
            return finance_reference()
