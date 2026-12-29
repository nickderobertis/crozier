



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_charts_v1analytics_symbol_analytics_type_request_analytics_type import (
        GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
    )
    from .get_api_charts_v1response_item import GetApiChartsV1ResponseItem
    from .get_api_charts_v1tick_type_request_tick_type import GetApiChartsV1TickTypeRequestTickType
    from .get_api_charts_v1tick_type_response_item import GetApiChartsV1TickTypeResponseItem
    from .get_api_charts_v1tick_type_symbol_request_tick_type import GetApiChartsV1TickTypeSymbolRequestTickType
    from .get_api_charts_v1tick_type_symbol_resolution_request_resolution import (
        GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
    )
    from .get_api_charts_v1tick_type_symbol_resolution_request_tick_type import (
        GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
    )
    from .get_api_charts_v1tick_type_symbol_response_item import GetApiChartsV1TickTypeSymbolResponseItem
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType": ".get_api_charts_v1analytics_symbol_analytics_type_request_analytics_type",
    "GetApiChartsV1ResponseItem": ".get_api_charts_v1response_item",
    "GetApiChartsV1TickTypeRequestTickType": ".get_api_charts_v1tick_type_request_tick_type",
    "GetApiChartsV1TickTypeResponseItem": ".get_api_charts_v1tick_type_response_item",
    "GetApiChartsV1TickTypeSymbolRequestTickType": ".get_api_charts_v1tick_type_symbol_request_tick_type",
    "GetApiChartsV1TickTypeSymbolResolutionRequestResolution": ".get_api_charts_v1tick_type_symbol_resolution_request_resolution",
    "GetApiChartsV1TickTypeSymbolResolutionRequestTickType": ".get_api_charts_v1tick_type_symbol_resolution_request_tick_type",
    "GetApiChartsV1TickTypeSymbolResponseItem": ".get_api_charts_v1tick_type_symbol_response_item",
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
    "GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType",
    "GetApiChartsV1ResponseItem",
    "GetApiChartsV1TickTypeRequestTickType",
    "GetApiChartsV1TickTypeResponseItem",
    "GetApiChartsV1TickTypeSymbolRequestTickType",
    "GetApiChartsV1TickTypeSymbolResolutionRequestResolution",
    "GetApiChartsV1TickTypeSymbolResolutionRequestTickType",
    "GetApiChartsV1TickTypeSymbolResponseItem",
]
