



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .app_store_info import AppStoreInfo
    from .app_store_metadata import AppStoreMetadata
    from .bad_request_error_body import BadRequestErrorBody
    from .base_response import BaseResponse
    from .category_info import CategoryInfo
    from .compose_app import ComposeApp
    from .compose_app_containers import ComposeAppContainers
    from .compose_app_store_info import ComposeAppStoreInfo
    from .compose_app_store_info_lists import ComposeAppStoreInfoLists
    from .compose_app_store_tag import ComposeAppStoreTag
    from .compose_app_validation_errors import ComposeAppValidationErrors
    from .compose_app_validation_errors_ports_in_use import ComposeAppValidationErrorsPortsInUse
    from .compose_app_validation_errors_ports_in_use_ports_in_use import ComposeAppValidationErrorsPortsInUsePortsInUse
    from .compose_app_validation_errors_ports_out_of_range import ComposeAppValidationErrorsPortsOutOfRange
    from .compose_app_with_store_info import ComposeAppWithStoreInfo
    from .container_summary import ContainerSummary
    from .device_store_info import DeviceStoreInfo
    from .env_store_info import EnvStoreInfo
    from .global_setting import GlobalSetting
    from .info import Info
    from .port_list import PortList
    from .port_store_info import PortStoreInfo
    from .scheme import Scheme
    from .store_app_author_type import StoreAppAuthorType
    from .store_app_id import StoreAppId
    from .tips_store_info import TipsStoreInfo
    from .upgradable_app_info import UpgradableAppInfo
    from .upgradable_app_info_status import UpgradableAppInfoStatus
    from .volume_store_info import VolumeStoreInfo
    from .web_app_grid_item import WebAppGridItem
    from .web_app_grid_item_app_type import WebAppGridItemAppType
_dynamic_imports: typing.Dict[str, str] = {
    "AppStoreInfo": ".app_store_info",
    "AppStoreMetadata": ".app_store_metadata",
    "BadRequestErrorBody": ".bad_request_error_body",
    "BaseResponse": ".base_response",
    "CategoryInfo": ".category_info",
    "ComposeApp": ".compose_app",
    "ComposeAppContainers": ".compose_app_containers",
    "ComposeAppStoreInfo": ".compose_app_store_info",
    "ComposeAppStoreInfoLists": ".compose_app_store_info_lists",
    "ComposeAppStoreTag": ".compose_app_store_tag",
    "ComposeAppValidationErrors": ".compose_app_validation_errors",
    "ComposeAppValidationErrorsPortsInUse": ".compose_app_validation_errors_ports_in_use",
    "ComposeAppValidationErrorsPortsInUsePortsInUse": ".compose_app_validation_errors_ports_in_use_ports_in_use",
    "ComposeAppValidationErrorsPortsOutOfRange": ".compose_app_validation_errors_ports_out_of_range",
    "ComposeAppWithStoreInfo": ".compose_app_with_store_info",
    "ContainerSummary": ".container_summary",
    "DeviceStoreInfo": ".device_store_info",
    "EnvStoreInfo": ".env_store_info",
    "GlobalSetting": ".global_setting",
    "Info": ".info",
    "PortList": ".port_list",
    "PortStoreInfo": ".port_store_info",
    "Scheme": ".scheme",
    "StoreAppAuthorType": ".store_app_author_type",
    "StoreAppId": ".store_app_id",
    "TipsStoreInfo": ".tips_store_info",
    "UpgradableAppInfo": ".upgradable_app_info",
    "UpgradableAppInfoStatus": ".upgradable_app_info_status",
    "VolumeStoreInfo": ".volume_store_info",
    "WebAppGridItem": ".web_app_grid_item",
    "WebAppGridItemAppType": ".web_app_grid_item_app_type",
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
    "AppStoreInfo",
    "AppStoreMetadata",
    "BadRequestErrorBody",
    "BaseResponse",
    "CategoryInfo",
    "ComposeApp",
    "ComposeAppContainers",
    "ComposeAppStoreInfo",
    "ComposeAppStoreInfoLists",
    "ComposeAppStoreTag",
    "ComposeAppValidationErrors",
    "ComposeAppValidationErrorsPortsInUse",
    "ComposeAppValidationErrorsPortsInUsePortsInUse",
    "ComposeAppValidationErrorsPortsOutOfRange",
    "ComposeAppWithStoreInfo",
    "ContainerSummary",
    "DeviceStoreInfo",
    "EnvStoreInfo",
    "GlobalSetting",
    "Info",
    "PortList",
    "PortStoreInfo",
    "Scheme",
    "StoreAppAuthorType",
    "StoreAppId",
    "TipsStoreInfo",
    "UpgradableAppInfo",
    "UpgradableAppInfoStatus",
    "VolumeStoreInfo",
    "WebAppGridItem",
    "WebAppGridItemAppType",
]
