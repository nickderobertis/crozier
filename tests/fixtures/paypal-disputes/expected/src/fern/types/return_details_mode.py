

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReturnDetailsMode(enum.StrEnum):
    """
    The method that the customer used to return the product.
    """

    SHIPPED = "SHIPPED"
    IN_PERSON = "IN_PERSON"

    def visit(self, shipped: typing.Callable[[], T_Result], in_person: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReturnDetailsMode.SHIPPED:
            return shipped()
        if self is ReturnDetailsMode.IN_PERSON:
            return in_person()
