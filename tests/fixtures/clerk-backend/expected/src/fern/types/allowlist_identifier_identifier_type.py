

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AllowlistIdentifierIdentifierType(enum.StrEnum):
    EMAIL_ADDRESS = "email_address"
    PHONE_NUMBER = "phone_number"
    WEB3WALLET = "web3_wallet"

    def visit(
        self,
        email_address: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        web3wallet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AllowlistIdentifierIdentifierType.EMAIL_ADDRESS:
            return email_address()
        if self is AllowlistIdentifierIdentifierType.PHONE_NUMBER:
            return phone_number()
        if self is AllowlistIdentifierIdentifierType.WEB3WALLET:
            return web3wallet()
