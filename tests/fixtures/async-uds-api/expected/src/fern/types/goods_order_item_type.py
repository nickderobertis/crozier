

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsOrderItemType(enum.StrEnum):
    """
    Item type.
    """

    ITEM = "ITEM"
    VARYING_ITEM = "VARYING_ITEM"

    def visit(self, item: typing.Callable[[], T_Result], varying_item: typing.Callable[[], T_Result]) -> T_Result:
        if self is GoodsOrderItemType.ITEM:
            return item()
        if self is GoodsOrderItemType.VARYING_ITEM:
            return varying_item()
