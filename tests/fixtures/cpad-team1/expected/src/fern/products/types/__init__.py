



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_product_response import CreateProductResponse
    from .get_product_cetegory_response import GetProductCetegoryResponse
    from .get_product_response import GetProductResponse
    from .list_order_products_response import ListOrderProductsResponse
    from .list_product_reviews_response import ListProductReviewsResponse
    from .list_products_response import ListProductsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateProductResponse": ".create_product_response",
    "GetProductCetegoryResponse": ".get_product_cetegory_response",
    "GetProductResponse": ".get_product_response",
    "ListOrderProductsResponse": ".list_order_products_response",
    "ListProductReviewsResponse": ".list_product_reviews_response",
    "ListProductsResponse": ".list_products_response",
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
    "CreateProductResponse",
    "GetProductCetegoryResponse",
    "GetProductResponse",
    "ListOrderProductsResponse",
    "ListProductReviewsResponse",
    "ListProductsResponse",
]
