



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType,
        GetApiChartsV1ResponseItem,
        GetApiChartsV1TickTypeRequestTickType,
        GetApiChartsV1TickTypeResponseItem,
        GetApiChartsV1TickTypeSymbolRequestTickType,
        GetApiChartsV1TickTypeSymbolResolutionRequestResolution,
        GetApiChartsV1TickTypeSymbolResolutionRequestTickType,
        GetApiChartsV1TickTypeSymbolResponseItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiChartsV1AnalyticsSymbolAnalyticsTypeRequestAnalyticsType": ".types",
    "GetApiChartsV1ResponseItem": ".types",
    "GetApiChartsV1TickTypeRequestTickType": ".types",
    "GetApiChartsV1TickTypeResponseItem": ".types",
    "GetApiChartsV1TickTypeSymbolRequestTickType": ".types",
    "GetApiChartsV1TickTypeSymbolResolutionRequestResolution": ".types",
    "GetApiChartsV1TickTypeSymbolResolutionRequestTickType": ".types",
    "GetApiChartsV1TickTypeSymbolResponseItem": ".types",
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
