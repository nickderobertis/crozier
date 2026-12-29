

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BlocklistIdentifierIdentifierType(enum.StrEnum):
    EMAIL_ADDRESS = "email_address"
    PHONE_NUMBER = "phone_number"
    WEB3WALLET = "web3_wallet"

    def visit(
        self,
        email_address: typing.Callable[[], T_Result],
        phone_number: typing.Callable[[], T_Result],
        web3wallet: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BlocklistIdentifierIdentifierType.EMAIL_ADDRESS:
            return email_address()
        if self is BlocklistIdentifierIdentifierType.PHONE_NUMBER:
            return phone_number()
        if self is BlocklistIdentifierIdentifierType.WEB3WALLET:
            return web3wallet()
