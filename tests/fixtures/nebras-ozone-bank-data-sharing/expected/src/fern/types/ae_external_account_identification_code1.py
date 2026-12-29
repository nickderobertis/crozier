

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeExternalAccountIdentificationCode1(enum.StrEnum):
    """
    Name of the identification scheme for the account. Encoded with allowable values published in an external list.
    """

    IBAN = "IBAN"
    ACCOUNT_NUMBER = "AccountNumber"
    MASKED_PAN = "MaskedPAN"
    MOBILE_NUMBER = "MobileNumber"
    UTILITY_NAME = "UtilityName"
    E_WALLET = "EWallet"

    def visit(
        self,
        iban: typing.Callable[[], T_Result],
        account_number: typing.Callable[[], T_Result],
        masked_pan: typing.Callable[[], T_Result],
        mobile_number: typing.Callable[[], T_Result],
        utility_name: typing.Callable[[], T_Result],
        e_wallet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeExternalAccountIdentificationCode1.IBAN:
            return iban()
        if self is AeExternalAccountIdentificationCode1.ACCOUNT_NUMBER:
            return account_number()
        if self is AeExternalAccountIdentificationCode1.MASKED_PAN:
            return masked_pan()
        if self is AeExternalAccountIdentificationCode1.MOBILE_NUMBER:
            return mobile_number()
        if self is AeExternalAccountIdentificationCode1.UTILITY_NAME:
            return utility_name()
        if self is AeExternalAccountIdentificationCode1.E_WALLET:
            return e_wallet()
