



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .app_store_list_response import AppStoreListResponse
    from .category_list_response import CategoryListResponse
    from .compose_app_main_stable_tag_response import ComposeAppMainStableTagResponse
    from .compose_app_response import ComposeAppResponse
    from .compose_app_service_stable_tag_response import ComposeAppServiceStableTagResponse
    from .compose_app_store_info_list_response import ComposeAppStoreInfoListResponse
    from .compose_app_store_info_response import ComposeAppStoreInfoResponse
    from .upgradable_app_list_response import UpgradableAppListResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AppStoreListResponse": ".app_store_list_response",
    "CategoryListResponse": ".category_list_response",
    "ComposeAppMainStableTagResponse": ".compose_app_main_stable_tag_response",
    "ComposeAppResponse": ".compose_app_response",
    "ComposeAppServiceStableTagResponse": ".compose_app_service_stable_tag_response",
    "ComposeAppStoreInfoListResponse": ".compose_app_store_info_list_response",
    "ComposeAppStoreInfoResponse": ".compose_app_store_info_response",
    "UpgradableAppListResponse": ".upgradable_app_list_response",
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
    "AppStoreListResponse",
    "CategoryListResponse",
    "ComposeAppMainStableTagResponse",
    "ComposeAppResponse",
    "ComposeAppServiceStableTagResponse",
    "ComposeAppStoreInfoListResponse",
    "ComposeAppStoreInfoResponse",
    "UpgradableAppListResponse",
]
