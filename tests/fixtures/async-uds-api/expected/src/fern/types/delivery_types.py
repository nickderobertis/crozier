

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeliveryTypes(enum.StrEnum):
    """
    Type of receiving the order.
    """

    PICKUP = "PICKUP"
    DELIVERY = "DELIVERY"

    def visit(self, pickup: typing.Callable[[], T_Result], delivery: typing.Callable[[], T_Result]) -> T_Result:
        if self is DeliveryTypes.PICKUP:
            return pickup()
        if self is DeliveryTypes.DELIVERY:
            return delivery()
