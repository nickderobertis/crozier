



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accounts_list_request_status import AccountsListRequestStatus
    from .accounts_list_response import AccountsListResponse
    from .accounts_list_response_data import AccountsListResponseData
    from .accounts_list_response_data_accounts_item import AccountsListResponseDataAccountsItem
    from .accounts_list_response_data_accounts_item_status import AccountsListResponseDataAccountsItemStatus
    from .accounts_revoke_response import AccountsRevokeResponse
    from .accounts_revoke_response_data import AccountsRevokeResponseData
    from .accounts_revoke_response_data_status import AccountsRevokeResponseDataStatus
_dynamic_imports: typing.Dict[str, str] = {
    "AccountsListRequestStatus": ".accounts_list_request_status",
    "AccountsListResponse": ".accounts_list_response",
    "AccountsListResponseData": ".accounts_list_response_data",
    "AccountsListResponseDataAccountsItem": ".accounts_list_response_data_accounts_item",
    "AccountsListResponseDataAccountsItemStatus": ".accounts_list_response_data_accounts_item_status",
    "AccountsRevokeResponse": ".accounts_revoke_response",
    "AccountsRevokeResponseData": ".accounts_revoke_response_data",
    "AccountsRevokeResponseDataStatus": ".accounts_revoke_response_data_status",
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
    "AccountsListRequestStatus",
    "AccountsListResponse",
    "AccountsListResponseData",
    "AccountsListResponseDataAccountsItem",
    "AccountsListResponseDataAccountsItemStatus",
    "AccountsRevokeResponse",
    "AccountsRevokeResponseData",
    "AccountsRevokeResponseDataStatus",
]
