

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeCreditorExternalAccountIdentificationCode(enum.StrEnum):
    """
    Name of the identification scheme, in a coded form as published in an external list.
    """

    IBAN = "IBAN"
    ACCOUNT_NUMBER = "AccountNumber"

    def visit(self, iban: typing.Callable[[], T_Result], account_number: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeCreditorExternalAccountIdentificationCode.IBAN:
            return iban()
        if self is AeCreditorExternalAccountIdentificationCode.ACCOUNT_NUMBER:
            return account_number()
