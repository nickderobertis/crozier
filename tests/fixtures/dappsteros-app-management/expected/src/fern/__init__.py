



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AppStoreInfo,
        AppStoreMetadata,
        BadRequestErrorBody,
        BaseResponse,
        CategoryInfo,
        ComposeApp,
        ComposeAppContainers,
        ComposeAppStoreInfo,
        ComposeAppStoreInfoLists,
        ComposeAppStoreTag,
        ComposeAppValidationErrors,
        ComposeAppValidationErrorsPortsInUse,
        ComposeAppValidationErrorsPortsInUsePortsInUse,
        ComposeAppValidationErrorsPortsOutOfRange,
        ComposeAppWithStoreInfo,
        ContainerSummary,
        DeviceStoreInfo,
        EnvStoreInfo,
        GlobalSetting,
        Info,
        PortList,
        PortStoreInfo,
        Scheme,
        StoreAppAuthorType,
        StoreAppId,
        TipsStoreInfo,
        UpgradableAppInfo,
        UpgradableAppInfoStatus,
        VolumeStoreInfo,
        WebAppGridItem,
        WebAppGridItemAppType,
    )
    from .errors import BadRequestError, ConflictError, InternalServerError, NotFoundError, ServiceUnavailableError
    from . import app_store_methods, common_methods, compose_methods, container_methods, image_methods, internal_methods
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .app_store_methods import (
        AppStoreListResponse,
        CategoryListResponse,
        ComposeAppMainStableTagResponse,
        ComposeAppResponse,
        ComposeAppServiceStableTagResponse,
        ComposeAppStoreInfoListResponse,
        ComposeAppStoreInfoResponse,
        UpgradableAppListResponse,
    )
    from .client import AsyncFernApi, FernApi
    from .common_methods import (
        ConvertRequestType,
        ConvertResponse,
        GetGlobalSettingResponse,
        GetGlobalSettingsResponse,
        UpdateGlobalSettingResponse,
    )
    from .compose_methods import (
        ComposeAppContainersResponse,
        ComposeAppLogsResponse,
        MyComposeAppListResponse,
        MyComposeAppResponse,
        SetComposeAppStatusRequestBody,
    )
    from .environment import FernApiEnvironment
    from .internal_methods import GetAppGridResponse
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AppStoreInfo": ".types",
    "AppStoreListResponse": ".app_store_methods",
    "AppStoreMetadata": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "BadRequestErrorBody": ".types",
    "BaseResponse": ".types",
    "CategoryInfo": ".types",
    "CategoryListResponse": ".app_store_methods",
    "ComposeApp": ".types",
    "ComposeAppContainers": ".types",
    "ComposeAppContainersResponse": ".compose_methods",
    "ComposeAppLogsResponse": ".compose_methods",
    "ComposeAppMainStableTagResponse": ".app_store_methods",
    "ComposeAppResponse": ".app_store_methods",
    "ComposeAppServiceStableTagResponse": ".app_store_methods",
    "ComposeAppStoreInfo": ".types",
    "ComposeAppStoreInfoListResponse": ".app_store_methods",
    "ComposeAppStoreInfoLists": ".types",
    "ComposeAppStoreInfoResponse": ".app_store_methods",
    "ComposeAppStoreTag": ".types",
    "ComposeAppValidationErrors": ".types",
    "ComposeAppValidationErrorsPortsInUse": ".types",
    "ComposeAppValidationErrorsPortsInUsePortsInUse": ".types",
    "ComposeAppValidationErrorsPortsOutOfRange": ".types",
    "ComposeAppWithStoreInfo": ".types",
    "ConflictError": ".errors",
    "ContainerSummary": ".types",
    "ConvertRequestType": ".common_methods",
    "ConvertResponse": ".common_methods",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeviceStoreInfo": ".types",
    "EnvStoreInfo": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "GetAppGridResponse": ".internal_methods",
    "GetGlobalSettingResponse": ".common_methods",
    "GetGlobalSettingsResponse": ".common_methods",
    "GlobalSetting": ".types",
    "Info": ".types",
    "InternalServerError": ".errors",
    "MyComposeAppListResponse": ".compose_methods",
    "MyComposeAppResponse": ".compose_methods",
    "NotFoundError": ".errors",
    "PortList": ".types",
    "PortStoreInfo": ".types",
    "Scheme": ".types",
    "ServiceUnavailableError": ".errors",
    "SetComposeAppStatusRequestBody": ".compose_methods",
    "StoreAppAuthorType": ".types",
    "StoreAppId": ".types",
    "TipsStoreInfo": ".types",
    "UpdateGlobalSettingResponse": ".common_methods",
    "UpgradableAppInfo": ".types",
    "UpgradableAppInfoStatus": ".types",
    "UpgradableAppListResponse": ".app_store_methods",
    "VolumeStoreInfo": ".types",
    "WebAppGridItem": ".types",
    "WebAppGridItemAppType": ".types",
    "__version__": ".version",
    "app_store_methods": ".app_store_methods",
    "common_methods": ".common_methods",
    "compose_methods": ".compose_methods",
    "container_methods": ".container_methods",
    "image_methods": ".image_methods",
    "internal_methods": ".internal_methods",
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
    "AppStoreListResponse",
    "AppStoreMetadata",
    "AsyncFernApi",
    "BadRequestError",
    "BadRequestErrorBody",
    "BaseResponse",
    "CategoryInfo",
    "CategoryListResponse",
    "ComposeApp",
    "ComposeAppContainers",
    "ComposeAppContainersResponse",
    "ComposeAppLogsResponse",
    "ComposeAppMainStableTagResponse",
    "ComposeAppResponse",
    "ComposeAppServiceStableTagResponse",
    "ComposeAppStoreInfo",
    "ComposeAppStoreInfoListResponse",
    "ComposeAppStoreInfoLists",
    "ComposeAppStoreInfoResponse",
    "ComposeAppStoreTag",
    "ComposeAppValidationErrors",
    "ComposeAppValidationErrorsPortsInUse",
    "ComposeAppValidationErrorsPortsInUsePortsInUse",
    "ComposeAppValidationErrorsPortsOutOfRange",
    "ComposeAppWithStoreInfo",
    "ConflictError",
    "ContainerSummary",
    "ConvertRequestType",
    "ConvertResponse",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeviceStoreInfo",
    "EnvStoreInfo",
    "FernApi",
    "FernApiEnvironment",
    "GetAppGridResponse",
    "GetGlobalSettingResponse",
    "GetGlobalSettingsResponse",
    "GlobalSetting",
    "Info",
    "InternalServerError",
    "MyComposeAppListResponse",
    "MyComposeAppResponse",
    "NotFoundError",
    "PortList",
    "PortStoreInfo",
    "Scheme",
    "ServiceUnavailableError",
    "SetComposeAppStatusRequestBody",
    "StoreAppAuthorType",
    "StoreAppId",
    "TipsStoreInfo",
    "UpdateGlobalSettingResponse",
    "UpgradableAppInfo",
    "UpgradableAppInfoStatus",
    "UpgradableAppListResponse",
    "VolumeStoreInfo",
    "WebAppGridItem",
    "WebAppGridItemAppType",
    "__version__",
    "app_store_methods",
    "common_methods",
    "compose_methods",
    "container_methods",
    "image_methods",
    "internal_methods",
]
