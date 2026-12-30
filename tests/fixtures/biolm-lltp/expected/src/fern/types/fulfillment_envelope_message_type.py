

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FulfillmentEnvelopeMessageType(enum.StrEnum):
    FULFILLMENT = "FULFILLMENT"

    def visit(self, fulfillment: typing.Callable[[], T_Result]) -> T_Result:
        if self is FulfillmentEnvelopeMessageType.FULFILLMENT:
            return fulfillment()
