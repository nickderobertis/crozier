

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PurchaseTokenAction(enum.StrEnum):
    """
    Purchase token type.
    """

    PURCHASE = "PURCHASE"
    BONUS_ITEMS_PURCHASE = "BONUS_ITEMS_PURCHASE"
    GOODS_ORDER_COMPLETE = "GOODS_ORDER_COMPLETE"
    CERTIFICATE = "CERTIFICATE"

    def visit(
        self,
        purchase: typing.Callable[[], T_Result],
        bonus_items_purchase: typing.Callable[[], T_Result],
        goods_order_complete: typing.Callable[[], T_Result],
        certificate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is PurchaseTokenAction.PURCHASE:
            return purchase()
        if self is PurchaseTokenAction.BONUS_ITEMS_PURCHASE:
            return bonus_items_purchase()
        if self is PurchaseTokenAction.GOODS_ORDER_COMPLETE:
            return goods_order_complete()
        if self is PurchaseTokenAction.CERTIFICATE:
            return certificate()
