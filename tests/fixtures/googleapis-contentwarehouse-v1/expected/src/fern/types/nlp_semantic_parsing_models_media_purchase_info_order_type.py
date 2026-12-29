

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaPurchaseInfoOrderType(enum.StrEnum):
    ORDER_TYPE_UNSPECIFIED = "ORDER_TYPE_UNSPECIFIED"
    PREORDER = "PREORDER"
    REGULAR = "REGULAR"

    def visit(
        self,
        order_type_unspecified: typing.Callable[[], T_Result],
        preorder: typing.Callable[[], T_Result],
        regular: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaPurchaseInfoOrderType.ORDER_TYPE_UNSPECIFIED:
            return order_type_unspecified()
        if self is NlpSemanticParsingModelsMediaPurchaseInfoOrderType.PREORDER:
            return preorder()
        if self is NlpSemanticParsingModelsMediaPurchaseInfoOrderType.REGULAR:
            return regular()
