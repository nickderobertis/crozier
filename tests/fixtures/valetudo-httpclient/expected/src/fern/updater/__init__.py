



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        GetApiV2UpdaterConfigResponse,
        GetApiV2UpdaterConfigResponseUpdateProvider,
        GetApiV2UpdaterStateResponse,
        GetApiV2UpdaterStateResponseFive,
        GetApiV2UpdaterStateResponseFour,
        GetApiV2UpdaterStateResponseOne,
        GetApiV2UpdaterStateResponseOneType,
        GetApiV2UpdaterStateResponseSix,
        GetApiV2UpdaterStateResponseThree,
        GetApiV2UpdaterStateResponseTwo,
        PutApiV2UpdaterConfigRequestUpdateProvider,
        PutApiV2UpdaterRequestAction,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2UpdaterConfigResponse": ".types",
    "GetApiV2UpdaterConfigResponseUpdateProvider": ".types",
    "GetApiV2UpdaterStateResponse": ".types",
    "GetApiV2UpdaterStateResponseFive": ".types",
    "GetApiV2UpdaterStateResponseFour": ".types",
    "GetApiV2UpdaterStateResponseOne": ".types",
    "GetApiV2UpdaterStateResponseOneType": ".types",
    "GetApiV2UpdaterStateResponseSix": ".types",
    "GetApiV2UpdaterStateResponseThree": ".types",
    "GetApiV2UpdaterStateResponseTwo": ".types",
    "PutApiV2UpdaterConfigRequestUpdateProvider": ".types",
    "PutApiV2UpdaterRequestAction": ".types",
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
    "GetApiV2UpdaterConfigResponse",
    "GetApiV2UpdaterConfigResponseUpdateProvider",
    "GetApiV2UpdaterStateResponse",
    "GetApiV2UpdaterStateResponseFive",
    "GetApiV2UpdaterStateResponseFour",
    "GetApiV2UpdaterStateResponseOne",
    "GetApiV2UpdaterStateResponseOneType",
    "GetApiV2UpdaterStateResponseSix",
    "GetApiV2UpdaterStateResponseThree",
    "GetApiV2UpdaterStateResponseTwo",
    "PutApiV2UpdaterConfigRequestUpdateProvider",
    "PutApiV2UpdaterRequestAction",
]
