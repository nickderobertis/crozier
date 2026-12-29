

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ProductDetailsProductReceived(enum.StrEnum):
    """
    Indicates whether the product was, or was not, received or returned.
    """

    YES = "YES"
    NO = "NO"
    RETURNED = "RETURNED"

    def visit(
        self,
        yes: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        returned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ProductDetailsProductReceived.YES:
            return yes()
        if self is ProductDetailsProductReceived.NO:
            return no()
        if self is ProductDetailsProductReceived.RETURNED:
            return returned()
