



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_assets_request_lifecycle_state_item import GetAssetsRequestLifecycleStateItem
    from .get_assets_request_omit_fields_item import GetAssetsRequestOmitFieldsItem
    from .get_assets_request_origin import GetAssetsRequestOrigin
    from .get_assets_request_sort import GetAssetsRequestSort
    from .get_assets_request_sort_dir import GetAssetsRequestSortDir
    from .get_discovered_asset_summaries_request_sort import GetDiscoveredAssetSummariesRequestSort
    from .get_discovered_asset_summaries_request_sort_dir import GetDiscoveredAssetSummariesRequestSortDir
_dynamic_imports: typing.Dict[str, str] = {
    "GetAssetsRequestLifecycleStateItem": ".get_assets_request_lifecycle_state_item",
    "GetAssetsRequestOmitFieldsItem": ".get_assets_request_omit_fields_item",
    "GetAssetsRequestOrigin": ".get_assets_request_origin",
    "GetAssetsRequestSort": ".get_assets_request_sort",
    "GetAssetsRequestSortDir": ".get_assets_request_sort_dir",
    "GetDiscoveredAssetSummariesRequestSort": ".get_discovered_asset_summaries_request_sort",
    "GetDiscoveredAssetSummariesRequestSortDir": ".get_discovered_asset_summaries_request_sort_dir",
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
    "GetAssetsRequestLifecycleStateItem",
    "GetAssetsRequestOmitFieldsItem",
    "GetAssetsRequestOrigin",
    "GetAssetsRequestSort",
    "GetAssetsRequestSortDir",
    "GetDiscoveredAssetSummariesRequestSort",
    "GetDiscoveredAssetSummariesRequestSortDir",
]
