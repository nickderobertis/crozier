

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeTransactionIndicatorsMerchantRiskReorderItemsIndicator(enum.StrEnum):
    """
    Indicates if the transaction is a reorder
    """

    FIRST_TIME_ORDER = "FirstTimeOrder"
    REORDER = "Reorder"

    def visit(
        self, first_time_order: typing.Callable[[], T_Result], reorder: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AeTransactionIndicatorsMerchantRiskReorderItemsIndicator.FIRST_TIME_ORDER:
            return first_time_order()
        if self is AeTransactionIndicatorsMerchantRiskReorderItemsIndicator.REORDER:
            return reorder()
