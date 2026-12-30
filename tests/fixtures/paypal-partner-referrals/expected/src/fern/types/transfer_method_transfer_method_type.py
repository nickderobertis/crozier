

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransferMethodTransferMethodType(enum.StrEnum):
    """
    Transfer Method type.
    """

    BANK_ACCOUNT = "BANK_ACCOUNT"
    PAYPAL = "PAYPAL"
    VENMO = "VENMO"
    WIRE_ACCOUNT = "WIRE_ACCOUNT"

    def visit(
        self,
        bank_account: typing.Callable[[], T_Result],
        paypal: typing.Callable[[], T_Result],
        venmo: typing.Callable[[], T_Result],
        wire_account: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransferMethodTransferMethodType.BANK_ACCOUNT:
            return bank_account()
        if self is TransferMethodTransferMethodType.PAYPAL:
            return paypal()
        if self is TransferMethodTransferMethodType.VENMO:
            return venmo()
        if self is TransferMethodTransferMethodType.WIRE_ACCOUNT:
            return wire_account()
