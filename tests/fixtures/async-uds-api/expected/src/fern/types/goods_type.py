

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodsType(enum.StrEnum):
    CATEGORY = "CATEGORY"
    ITEM = "ITEM"
    VARYING_ITEM = "VARYING_ITEM"

    def visit(
        self,
        category: typing.Callable[[], T_Result],
        item: typing.Callable[[], T_Result],
        varying_item: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodsType.CATEGORY:
            return category()
        if self is GoodsType.ITEM:
            return item()
        if self is GoodsType.VARYING_ITEM:
            return varying_item()
