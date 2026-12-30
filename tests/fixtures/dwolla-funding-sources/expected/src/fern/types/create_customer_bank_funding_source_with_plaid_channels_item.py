

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCustomerBankFundingSourceWithPlaidChannelsItem(enum.StrEnum):
    WIRE = "wire"

    def visit(self, wire: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateCustomerBankFundingSourceWithPlaidChannelsItem.WIRE:
            return wire()
