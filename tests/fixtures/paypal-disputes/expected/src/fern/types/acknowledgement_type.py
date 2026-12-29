

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AcknowledgementType(enum.StrEnum):
    """
    The type of acknowledgement allowed for the merchant after the customer has returned the item. The merchant can update whether the item was received and is as expected or if the item was not received.
    """

    ITEM_RECEIVED = "ITEM_RECEIVED"
    ITEM_NOT_RECEIVED = "ITEM_NOT_RECEIVED"
    DAMAGED = "DAMAGED"
    EMPTY_PACKAGE_OR_DIFFERENT = "EMPTY_PACKAGE_OR_DIFFERENT"
    MISSING_ITEMS = "MISSING_ITEMS"

    def visit(
        self,
        item_received: typing.Callable[[], T_Result],
        item_not_received: typing.Callable[[], T_Result],
        damaged: typing.Callable[[], T_Result],
        empty_package_or_different: typing.Callable[[], T_Result],
        missing_items: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AcknowledgementType.ITEM_RECEIVED:
            return item_received()
        if self is AcknowledgementType.ITEM_NOT_RECEIVED:
            return item_not_received()
        if self is AcknowledgementType.DAMAGED:
            return damaged()
        if self is AcknowledgementType.EMPTY_PACKAGE_OR_DIFFERENT:
            return empty_package_or_different()
        if self is AcknowledgementType.MISSING_ITEMS:
            return missing_items()
