

import typing

from ...types.goods_order_item_new import GoodsOrderItemNew
from ...types.goods_order_item_update import GoodsOrderItemUpdate

GoodsOrderUpdateItemsItem = typing.Union[GoodsOrderItemUpdate, GoodsOrderItemNew]
