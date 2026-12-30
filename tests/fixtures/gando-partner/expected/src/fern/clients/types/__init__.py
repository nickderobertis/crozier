



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .clients_create_response import ClientsCreateResponse
    from .clients_create_response_data import ClientsCreateResponseData
    from .clients_list_response import ClientsListResponse
    from .clients_list_response_data import ClientsListResponseData
    from .clients_list_response_data_items_item import ClientsListResponseDataItemsItem
    from .clients_list_response_data_items_item_client_type import ClientsListResponseDataItemsItemClientType
    from .clients_list_response_data_pagination import ClientsListResponseDataPagination
    from .clients_update_response import ClientsUpdateResponse
    from .clients_update_response_data import ClientsUpdateResponseData
    from .clients_update_response_data_client_type import ClientsUpdateResponseDataClientType
_dynamic_imports: typing.Dict[str, str] = {
    "ClientsCreateResponse": ".clients_create_response",
    "ClientsCreateResponseData": ".clients_create_response_data",
    "ClientsListResponse": ".clients_list_response",
    "ClientsListResponseData": ".clients_list_response_data",
    "ClientsListResponseDataItemsItem": ".clients_list_response_data_items_item",
    "ClientsListResponseDataItemsItemClientType": ".clients_list_response_data_items_item_client_type",
    "ClientsListResponseDataPagination": ".clients_list_response_data_pagination",
    "ClientsUpdateResponse": ".clients_update_response",
    "ClientsUpdateResponseData": ".clients_update_response_data",
    "ClientsUpdateResponseDataClientType": ".clients_update_response_data_client_type",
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
    "ClientsCreateResponse",
    "ClientsCreateResponseData",
    "ClientsListResponse",
    "ClientsListResponseData",
    "ClientsListResponseDataItemsItem",
    "ClientsListResponseDataItemsItemClientType",
    "ClientsListResponseDataPagination",
    "ClientsUpdateResponse",
    "ClientsUpdateResponseData",
    "ClientsUpdateResponseDataClientType",
]
