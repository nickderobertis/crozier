



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_admin_analytics_collections_response_item import GetAdminAnalyticsCollectionsResponseItem
    from .get_admin_analytics_endpoints_response_item import GetAdminAnalyticsEndpointsResponseItem
    from .get_admin_analytics_monthly_response_item import GetAdminAnalyticsMonthlyResponseItem
    from .get_admin_analytics_storage_response import GetAdminAnalyticsStorageResponse
    from .get_admin_analytics_storage_response_top_file_types_item import (
        GetAdminAnalyticsStorageResponseTopFileTypesItem,
    )
    from .get_admin_analytics_top_users_response_item import GetAdminAnalyticsTopUsersResponseItem
    from .get_admin_analytics_user_growth_response_item import GetAdminAnalyticsUserGrowthResponseItem
    from .get_admin_users_user_id_analytics_response import GetAdminUsersUserIdAnalyticsResponse
    from .get_admin_users_user_id_analytics_response_daily_usage_item import (
        GetAdminUsersUserIdAnalyticsResponseDailyUsageItem,
    )
    from .get_admin_users_user_id_analytics_response_monthly_usage_item import (
        GetAdminUsersUserIdAnalyticsResponseMonthlyUsageItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetAdminAnalyticsCollectionsResponseItem": ".get_admin_analytics_collections_response_item",
    "GetAdminAnalyticsEndpointsResponseItem": ".get_admin_analytics_endpoints_response_item",
    "GetAdminAnalyticsMonthlyResponseItem": ".get_admin_analytics_monthly_response_item",
    "GetAdminAnalyticsStorageResponse": ".get_admin_analytics_storage_response",
    "GetAdminAnalyticsStorageResponseTopFileTypesItem": ".get_admin_analytics_storage_response_top_file_types_item",
    "GetAdminAnalyticsTopUsersResponseItem": ".get_admin_analytics_top_users_response_item",
    "GetAdminAnalyticsUserGrowthResponseItem": ".get_admin_analytics_user_growth_response_item",
    "GetAdminUsersUserIdAnalyticsResponse": ".get_admin_users_user_id_analytics_response",
    "GetAdminUsersUserIdAnalyticsResponseDailyUsageItem": ".get_admin_users_user_id_analytics_response_daily_usage_item",
    "GetAdminUsersUserIdAnalyticsResponseMonthlyUsageItem": ".get_admin_users_user_id_analytics_response_monthly_usage_item",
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
    "GetAdminAnalyticsCollectionsResponseItem",
    "GetAdminAnalyticsEndpointsResponseItem",
    "GetAdminAnalyticsMonthlyResponseItem",
    "GetAdminAnalyticsStorageResponse",
    "GetAdminAnalyticsStorageResponseTopFileTypesItem",
    "GetAdminAnalyticsTopUsersResponseItem",
    "GetAdminAnalyticsUserGrowthResponseItem",
    "GetAdminUsersUserIdAnalyticsResponse",
    "GetAdminUsersUserIdAnalyticsResponseDailyUsageItem",
    "GetAdminUsersUserIdAnalyticsResponseMonthlyUsageItem",
]
