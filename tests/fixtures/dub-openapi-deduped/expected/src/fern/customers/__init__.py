



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        CreateCustomerResponse,
        CreateCustomerResponseDiscount,
        CreateCustomerResponseDiscountInterval,
        CreateCustomerResponseDiscountType,
        CreateCustomerResponseLink,
        CreateCustomerResponsePartner,
        DeleteCustomerResponse,
        GetCustomerResponse,
        GetCustomerResponseDiscount,
        GetCustomerResponseDiscountInterval,
        GetCustomerResponseDiscountType,
        GetCustomerResponseLink,
        GetCustomerResponsePartner,
        GetCustomersResponseItem,
        GetCustomersResponseItemDiscount,
        GetCustomersResponseItemDiscountInterval,
        GetCustomersResponseItemDiscountType,
        GetCustomersResponseItemLink,
        GetCustomersResponseItemPartner,
        UpdateCustomerResponse,
        UpdateCustomerResponseDiscount,
        UpdateCustomerResponseDiscountInterval,
        UpdateCustomerResponseDiscountType,
        UpdateCustomerResponseLink,
        UpdateCustomerResponsePartner,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "CreateCustomerResponse": ".types",
    "CreateCustomerResponseDiscount": ".types",
    "CreateCustomerResponseDiscountInterval": ".types",
    "CreateCustomerResponseDiscountType": ".types",
    "CreateCustomerResponseLink": ".types",
    "CreateCustomerResponsePartner": ".types",
    "DeleteCustomerResponse": ".types",
    "GetCustomerResponse": ".types",
    "GetCustomerResponseDiscount": ".types",
    "GetCustomerResponseDiscountInterval": ".types",
    "GetCustomerResponseDiscountType": ".types",
    "GetCustomerResponseLink": ".types",
    "GetCustomerResponsePartner": ".types",
    "GetCustomersResponseItem": ".types",
    "GetCustomersResponseItemDiscount": ".types",
    "GetCustomersResponseItemDiscountInterval": ".types",
    "GetCustomersResponseItemDiscountType": ".types",
    "GetCustomersResponseItemLink": ".types",
    "GetCustomersResponseItemPartner": ".types",
    "UpdateCustomerResponse": ".types",
    "UpdateCustomerResponseDiscount": ".types",
    "UpdateCustomerResponseDiscountInterval": ".types",
    "UpdateCustomerResponseDiscountType": ".types",
    "UpdateCustomerResponseLink": ".types",
    "UpdateCustomerResponsePartner": ".types",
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
    "CreateCustomerResponse",
    "CreateCustomerResponseDiscount",
    "CreateCustomerResponseDiscountInterval",
    "CreateCustomerResponseDiscountType",
    "CreateCustomerResponseLink",
    "CreateCustomerResponsePartner",
    "DeleteCustomerResponse",
    "GetCustomerResponse",
    "GetCustomerResponseDiscount",
    "GetCustomerResponseDiscountInterval",
    "GetCustomerResponseDiscountType",
    "GetCustomerResponseLink",
    "GetCustomerResponsePartner",
    "GetCustomersResponseItem",
    "GetCustomersResponseItemDiscount",
    "GetCustomersResponseItemDiscountInterval",
    "GetCustomersResponseItemDiscountType",
    "GetCustomersResponseItemLink",
    "GetCustomersResponseItemPartner",
    "UpdateCustomerResponse",
    "UpdateCustomerResponseDiscount",
    "UpdateCustomerResponseDiscountInterval",
    "UpdateCustomerResponseDiscountType",
    "UpdateCustomerResponseLink",
    "UpdateCustomerResponsePartner",
]
