

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PaymentMethodType(enum.StrEnum):
    CARD = "card"
    ACH_BANK_ACCOUNT = "ach_bank_account"
    WIRE = "wire"

    def visit(
        self,
        card: typing.Callable[[], T_Result],
        ach_bank_account: typing.Callable[[], T_Result],
        wire: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PaymentMethodType.CARD:
            return card()
        if self is PaymentMethodType.ACH_BANK_ACCOUNT:
            return ach_bank_account()
        if self is PaymentMethodType.WIRE:
            return wire()
