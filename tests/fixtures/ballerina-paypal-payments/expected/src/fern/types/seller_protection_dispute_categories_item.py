

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SellerProtectionDisputeCategoriesItem(enum.StrEnum):
    """
    The condition that is covered for the transaction.
    """

    ITEM_NOT_RECEIVED = "ITEM_NOT_RECEIVED"
    UNAUTHORIZED_TRANSACTION = "UNAUTHORIZED_TRANSACTION"

    def visit(
        self, item_not_received: typing.Callable[[], T_Result], unauthorized_transaction: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is SellerProtectionDisputeCategoriesItem.ITEM_NOT_RECEIVED:
            return item_not_received()
        if self is SellerProtectionDisputeCategoriesItem.UNAUTHORIZED_TRANSACTION:
            return unauthorized_transaction()
