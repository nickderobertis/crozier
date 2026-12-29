

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsListResponseDataItemsItemCurrency(enum.StrEnum):
    """
    Currency code (always EUR)
    """

    EUR = "EUR"

    def visit(self, eur: typing.Callable[[], T_Result]) -> T_Result:
        if self is DepositsListResponseDataItemsItemCurrency.EUR:
            return eur()
