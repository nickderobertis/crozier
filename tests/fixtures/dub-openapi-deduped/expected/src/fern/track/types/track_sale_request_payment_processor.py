

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class TrackSaleRequestPaymentProcessor(enum.StrEnum):
    """
    The payment processor via which the sale was made.
    """

    STRIPE = "stripe"
    SHOPIFY = "shopify"
    PADDLE = "paddle"

    def visit(
        self,
        stripe: typing.Callable[[], T_Result],
        shopify: typing.Callable[[], T_Result],
        paddle: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrackSaleRequestPaymentProcessor.STRIPE:
            return stripe()
        if self is TrackSaleRequestPaymentProcessor.SHOPIFY:
            return shopify()
        if self is TrackSaleRequestPaymentProcessor.PADDLE:
            return paddle()
