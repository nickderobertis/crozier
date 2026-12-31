



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_customer_response import CreateCustomerResponse
    from .create_customer_response_discount import CreateCustomerResponseDiscount
    from .create_customer_response_discount_interval import CreateCustomerResponseDiscountInterval
    from .create_customer_response_discount_type import CreateCustomerResponseDiscountType
    from .create_customer_response_link import CreateCustomerResponseLink
    from .create_customer_response_partner import CreateCustomerResponsePartner
    from .delete_customer_response import DeleteCustomerResponse
    from .get_customer_response import GetCustomerResponse
    from .get_customer_response_discount import GetCustomerResponseDiscount
    from .get_customer_response_discount_interval import GetCustomerResponseDiscountInterval
    from .get_customer_response_discount_type import GetCustomerResponseDiscountType
    from .get_customer_response_link import GetCustomerResponseLink
    from .get_customer_response_partner import GetCustomerResponsePartner
    from .get_customers_response_item import GetCustomersResponseItem
    from .get_customers_response_item_discount import GetCustomersResponseItemDiscount
    from .get_customers_response_item_discount_interval import GetCustomersResponseItemDiscountInterval
    from .get_customers_response_item_discount_type import GetCustomersResponseItemDiscountType
    from .get_customers_response_item_link import GetCustomersResponseItemLink
    from .get_customers_response_item_partner import GetCustomersResponseItemPartner
    from .update_customer_response import UpdateCustomerResponse
    from .update_customer_response_discount import UpdateCustomerResponseDiscount
    from .update_customer_response_discount_interval import UpdateCustomerResponseDiscountInterval
    from .update_customer_response_discount_type import UpdateCustomerResponseDiscountType
    from .update_customer_response_link import UpdateCustomerResponseLink
    from .update_customer_response_partner import UpdateCustomerResponsePartner
_dynamic_imports: typing.Dict[str, str] = {
    "CreateCustomerResponse": ".create_customer_response",
    "CreateCustomerResponseDiscount": ".create_customer_response_discount",
    "CreateCustomerResponseDiscountInterval": ".create_customer_response_discount_interval",
    "CreateCustomerResponseDiscountType": ".create_customer_response_discount_type",
    "CreateCustomerResponseLink": ".create_customer_response_link",
    "CreateCustomerResponsePartner": ".create_customer_response_partner",
    "DeleteCustomerResponse": ".delete_customer_response",
    "GetCustomerResponse": ".get_customer_response",
    "GetCustomerResponseDiscount": ".get_customer_response_discount",
    "GetCustomerResponseDiscountInterval": ".get_customer_response_discount_interval",
    "GetCustomerResponseDiscountType": ".get_customer_response_discount_type",
    "GetCustomerResponseLink": ".get_customer_response_link",
    "GetCustomerResponsePartner": ".get_customer_response_partner",
    "GetCustomersResponseItem": ".get_customers_response_item",
    "GetCustomersResponseItemDiscount": ".get_customers_response_item_discount",
    "GetCustomersResponseItemDiscountInterval": ".get_customers_response_item_discount_interval",
    "GetCustomersResponseItemDiscountType": ".get_customers_response_item_discount_type",
    "GetCustomersResponseItemLink": ".get_customers_response_item_link",
    "GetCustomersResponseItemPartner": ".get_customers_response_item_partner",
    "UpdateCustomerResponse": ".update_customer_response",
    "UpdateCustomerResponseDiscount": ".update_customer_response_discount",
    "UpdateCustomerResponseDiscountInterval": ".update_customer_response_discount_interval",
    "UpdateCustomerResponseDiscountType": ".update_customer_response_discount_type",
    "UpdateCustomerResponseLink": ".update_customer_response_link",
    "UpdateCustomerResponsePartner": ".update_customer_response_partner",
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
