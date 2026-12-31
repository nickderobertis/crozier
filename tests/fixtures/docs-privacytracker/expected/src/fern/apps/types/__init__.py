



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_apps_id_history_stats_response import GetApiAppsIdHistoryStatsResponse
    from .get_api_apps_id_history_stats_response_category_trend_item import (
        GetApiAppsIdHistoryStatsResponseCategoryTrendItem,
    )
    from .get_api_apps_id_history_stats_response_quarterly_item import GetApiAppsIdHistoryStatsResponseQuarterlyItem
    from .get_api_apps_request_meta import GetApiAppsRequestMeta
    from .get_api_apps_request_view import GetApiAppsRequestView
    from .get_api_apps_response import GetApiAppsResponse
    from .post_api_apps_id_import_history_response import PostApiAppsIdImportHistoryResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiAppsIdHistoryStatsResponse": ".get_api_apps_id_history_stats_response",
    "GetApiAppsIdHistoryStatsResponseCategoryTrendItem": ".get_api_apps_id_history_stats_response_category_trend_item",
    "GetApiAppsIdHistoryStatsResponseQuarterlyItem": ".get_api_apps_id_history_stats_response_quarterly_item",
    "GetApiAppsRequestMeta": ".get_api_apps_request_meta",
    "GetApiAppsRequestView": ".get_api_apps_request_view",
    "GetApiAppsResponse": ".get_api_apps_response",
    "PostApiAppsIdImportHistoryResponse": ".post_api_apps_id_import_history_response",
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
    "GetApiAppsIdHistoryStatsResponse",
    "GetApiAppsIdHistoryStatsResponseCategoryTrendItem",
    "GetApiAppsIdHistoryStatsResponseQuarterlyItem",
    "GetApiAppsRequestMeta",
    "GetApiAppsRequestView",
    "GetApiAppsResponse",
    "PostApiAppsIdImportHistoryResponse",
]
