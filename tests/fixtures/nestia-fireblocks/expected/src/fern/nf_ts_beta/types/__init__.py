



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_nf_ts_request_order import GetNfTsRequestOrder
    from .get_nf_ts_request_sort_item import GetNfTsRequestSortItem
    from .get_nf_ts_response import GetNfTsResponse
    from .get_owned_nf_ts_request_blockchain_descriptor import GetOwnedNfTsRequestBlockchainDescriptor
    from .get_owned_nf_ts_request_order import GetOwnedNfTsRequestOrder
    from .get_owned_nf_ts_request_sort_item import GetOwnedNfTsRequestSortItem
    from .get_owned_nf_ts_request_status import GetOwnedNfTsRequestStatus
    from .get_owned_nf_ts_response import GetOwnedNfTsResponse
    from .list_owned_collections_request_order import ListOwnedCollectionsRequestOrder
    from .list_owned_collections_request_sort_item import ListOwnedCollectionsRequestSortItem
    from .list_owned_collections_response import ListOwnedCollectionsResponse
    from .refresh_nft_ownership_by_vault_request_blockchain_descriptor import (
        RefreshNftOwnershipByVaultRequestBlockchainDescriptor,
    )
    from .update_token_ownership_status_dto_status import UpdateTokenOwnershipStatusDtoStatus
_dynamic_imports: typing.Dict[str, str] = {
    "GetNfTsRequestOrder": ".get_nf_ts_request_order",
    "GetNfTsRequestSortItem": ".get_nf_ts_request_sort_item",
    "GetNfTsResponse": ".get_nf_ts_response",
    "GetOwnedNfTsRequestBlockchainDescriptor": ".get_owned_nf_ts_request_blockchain_descriptor",
    "GetOwnedNfTsRequestOrder": ".get_owned_nf_ts_request_order",
    "GetOwnedNfTsRequestSortItem": ".get_owned_nf_ts_request_sort_item",
    "GetOwnedNfTsRequestStatus": ".get_owned_nf_ts_request_status",
    "GetOwnedNfTsResponse": ".get_owned_nf_ts_response",
    "ListOwnedCollectionsRequestOrder": ".list_owned_collections_request_order",
    "ListOwnedCollectionsRequestSortItem": ".list_owned_collections_request_sort_item",
    "ListOwnedCollectionsResponse": ".list_owned_collections_response",
    "RefreshNftOwnershipByVaultRequestBlockchainDescriptor": ".refresh_nft_ownership_by_vault_request_blockchain_descriptor",
    "UpdateTokenOwnershipStatusDtoStatus": ".update_token_ownership_status_dto_status",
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
    "GetNfTsRequestOrder",
    "GetNfTsRequestSortItem",
    "GetNfTsResponse",
    "GetOwnedNfTsRequestBlockchainDescriptor",
    "GetOwnedNfTsRequestOrder",
    "GetOwnedNfTsRequestSortItem",
    "GetOwnedNfTsRequestStatus",
    "GetOwnedNfTsResponse",
    "ListOwnedCollectionsRequestOrder",
    "ListOwnedCollectionsRequestSortItem",
    "ListOwnedCollectionsResponse",
    "RefreshNftOwnershipByVaultRequestBlockchainDescriptor",
    "UpdateTokenOwnershipStatusDtoStatus",
]
