



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .goods_order_update_items_item import GoodsOrderUpdateItemsItem
    from .post_goods_orders_id_change_status_request_order_status import PostGoodsOrdersIdChangeStatusRequestOrderStatus
    from .post_goods_orders_id_code_response import PostGoodsOrdersIdCodeResponse
    from .post_goods_orders_id_complete_response import PostGoodsOrdersIdCompleteResponse
    from .post_goods_orders_id_complete_response_transaction import PostGoodsOrdersIdCompleteResponseTransaction
_dynamic_imports: typing.Dict[str, str] = {
    "GoodsOrderUpdateItemsItem": ".goods_order_update_items_item",
    "PostGoodsOrdersIdChangeStatusRequestOrderStatus": ".post_goods_orders_id_change_status_request_order_status",
    "PostGoodsOrdersIdCodeResponse": ".post_goods_orders_id_code_response",
    "PostGoodsOrdersIdCompleteResponse": ".post_goods_orders_id_complete_response",
    "PostGoodsOrdersIdCompleteResponseTransaction": ".post_goods_orders_id_complete_response_transaction",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "GoodsOrderUpdateItemsItem",
    "PostGoodsOrdersIdChangeStatusRequestOrderStatus",
    "PostGoodsOrdersIdCodeResponse",
    "PostGoodsOrdersIdCompleteResponse",
    "PostGoodsOrdersIdCompleteResponseTransaction",
]
