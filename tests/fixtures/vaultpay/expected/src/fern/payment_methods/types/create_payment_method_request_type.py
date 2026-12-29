

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreatePaymentMethodRequestType(enum.StrEnum):
    CARD = "card"
    ACH_BANK_ACCOUNT = "ach_bank_account"
    WIRE = "wire"

    def visit(
        self,
        card: typing.Callable[[], T_Result],
        ach_bank_account: typing.Callable[[], T_Result],
        wire: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreatePaymentMethodRequestType.CARD:
            return card()
        if self is CreatePaymentMethodRequestType.ACH_BANK_ACCOUNT:
            return ach_bank_account()
        if self is CreatePaymentMethodRequestType.WIRE:
            return wire()
