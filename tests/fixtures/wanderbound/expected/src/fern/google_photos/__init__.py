



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        MatchMediaResponseItem,
        MatchMediaResponseItem_DownloadInProgress,
        MatchMediaResponseItem_MatchCompleted,
        MatchMediaResponseItem_MatchInProgress,
        MatchMediaResponseItem_UpgradeCompleted,
        MatchMediaResponseItem_UpgradeFailed,
        UpgradeMediaResponseItem,
        UpgradeMediaResponseItem_DownloadInProgress,
        UpgradeMediaResponseItem_MatchCompleted,
        UpgradeMediaResponseItem_MatchInProgress,
        UpgradeMediaResponseItem_UpgradeCompleted,
        UpgradeMediaResponseItem_UpgradeFailed,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "MatchMediaResponseItem": ".types",
    "MatchMediaResponseItem_DownloadInProgress": ".types",
    "MatchMediaResponseItem_MatchCompleted": ".types",
    "MatchMediaResponseItem_MatchInProgress": ".types",
    "MatchMediaResponseItem_UpgradeCompleted": ".types",
    "MatchMediaResponseItem_UpgradeFailed": ".types",
    "UpgradeMediaResponseItem": ".types",
    "UpgradeMediaResponseItem_DownloadInProgress": ".types",
    "UpgradeMediaResponseItem_MatchCompleted": ".types",
    "UpgradeMediaResponseItem_MatchInProgress": ".types",
    "UpgradeMediaResponseItem_UpgradeCompleted": ".types",
    "UpgradeMediaResponseItem_UpgradeFailed": ".types",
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
    "MatchMediaResponseItem",
    "MatchMediaResponseItem_DownloadInProgress",
    "MatchMediaResponseItem_MatchCompleted",
    "MatchMediaResponseItem_MatchInProgress",
    "MatchMediaResponseItem_UpgradeCompleted",
    "MatchMediaResponseItem_UpgradeFailed",
    "UpgradeMediaResponseItem",
    "UpgradeMediaResponseItem_DownloadInProgress",
    "UpgradeMediaResponseItem_MatchCompleted",
    "UpgradeMediaResponseItem_MatchInProgress",
    "UpgradeMediaResponseItem_UpgradeCompleted",
    "UpgradeMediaResponseItem_UpgradeFailed",
]
