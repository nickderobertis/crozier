

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AddressDtoAddressCategoriesItem(enum.StrEnum):
    """
    Address category
    """

    POSTAL_ADDRESS = "POSTAL_ADDRESS"
    INVOICE_ADDRESS = "INVOICE_ADDRESS"
    VISITING_ADDRESS = "VISITING_ADDRESS"

    def visit(
        self,
        postal_address: typing.Callable[[], T_Result],
        invoice_address: typing.Callable[[], T_Result],
        visiting_address: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AddressDtoAddressCategoriesItem.POSTAL_ADDRESS:
            return postal_address()
        if self is AddressDtoAddressCategoriesItem.INVOICE_ADDRESS:
            return invoice_address()
        if self is AddressDtoAddressCategoriesItem.VISITING_ADDRESS:
            return visiting_address()
