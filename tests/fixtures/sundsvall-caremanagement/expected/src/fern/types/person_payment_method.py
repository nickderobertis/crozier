

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PersonPaymentMethod(enum.StrEnum):
    """
    Payment method
    """

    BANK_ACCOUNT = "BANK_ACCOUNT"
    OTHER = "OTHER"

    def visit(self, bank_account: typing.Callable[[], T_Result], other: typing.Callable[[], T_Result]) -> T_Result:
        if self is PersonPaymentMethod.BANK_ACCOUNT:
            return bank_account()
        if self is PersonPaymentMethod.OTHER:
            return other()
