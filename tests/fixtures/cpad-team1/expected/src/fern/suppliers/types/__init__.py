



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_supplier_response import CreateSupplierResponse
    from .get_supplier_response import GetSupplierResponse
    from .list_supplier_products_response import ListSupplierProductsResponse
    from .list_supplier_reviews_response import ListSupplierReviewsResponse
    from .list_supplier_sales_response import ListSupplierSalesResponse
    from .list_suppliers_response import ListSuppliersResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateSupplierResponse": ".create_supplier_response",
    "GetSupplierResponse": ".get_supplier_response",
    "ListSupplierProductsResponse": ".list_supplier_products_response",
    "ListSupplierReviewsResponse": ".list_supplier_reviews_response",
    "ListSupplierSalesResponse": ".list_supplier_sales_response",
    "ListSuppliersResponse": ".list_suppliers_response",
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
    "CreateSupplierResponse",
    "GetSupplierResponse",
    "ListSupplierProductsResponse",
    "ListSupplierReviewsResponse",
    "ListSupplierSalesResponse",
    "ListSuppliersResponse",
]
