

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DisputeReason(enum.StrEnum):
    FRAUDULENT = "fraudulent"
    UNRECOGNIZED = "unrecognized"
    DUPLICATE = "duplicate"
    PRODUCT_NOT_RECEIVED = "product_not_received"
    PRODUCT_UNACCEPTABLE = "product_unacceptable"
    SUBSCRIPTION_CANCELED = "subscription_canceled"
    OTHER = "other"

    def visit(
        self,
        fraudulent: typing.Callable[[], T_Result],
        unrecognized: typing.Callable[[], T_Result],
        duplicate: typing.Callable[[], T_Result],
        product_not_received: typing.Callable[[], T_Result],
        product_unacceptable: typing.Callable[[], T_Result],
        subscription_canceled: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DisputeReason.FRAUDULENT:
            return fraudulent()
        if self is DisputeReason.UNRECOGNIZED:
            return unrecognized()
        if self is DisputeReason.DUPLICATE:
            return duplicate()
        if self is DisputeReason.PRODUCT_NOT_RECEIVED:
            return product_not_received()
        if self is DisputeReason.PRODUCT_UNACCEPTABLE:
            return product_unacceptable()
        if self is DisputeReason.SUBSCRIPTION_CANCELED:
            return subscription_canceled()
        if self is DisputeReason.OTHER:
            return other()
