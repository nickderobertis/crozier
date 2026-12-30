

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessageType(enum.StrEnum):
    """
    Message type discriminator
    """

    ORDER = "ORDER"
    STATUS = "STATUS"
    FULFILLMENT = "FULFILLMENT"
    RESULT = "RESULT"

    def visit(
        self,
        order: typing.Callable[[], T_Result],
        status: typing.Callable[[], T_Result],
        fulfillment: typing.Callable[[], T_Result],
        result: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MessageType.ORDER:
            return order()
        if self is MessageType.STATUS:
            return status()
        if self is MessageType.FULFILLMENT:
            return fulfillment()
        if self is MessageType.RESULT:
            return result()
