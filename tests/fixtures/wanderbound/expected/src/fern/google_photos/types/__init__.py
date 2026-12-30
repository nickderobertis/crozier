



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .match_media_response_item import (
        MatchMediaResponseItem,
        MatchMediaResponseItem_DownloadInProgress,
        MatchMediaResponseItem_MatchCompleted,
        MatchMediaResponseItem_MatchInProgress,
        MatchMediaResponseItem_UpgradeCompleted,
        MatchMediaResponseItem_UpgradeFailed,
    )
    from .upgrade_media_response_item import (
        UpgradeMediaResponseItem,
        UpgradeMediaResponseItem_DownloadInProgress,
        UpgradeMediaResponseItem_MatchCompleted,
        UpgradeMediaResponseItem_MatchInProgress,
        UpgradeMediaResponseItem_UpgradeCompleted,
        UpgradeMediaResponseItem_UpgradeFailed,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "MatchMediaResponseItem": ".match_media_response_item",
    "MatchMediaResponseItem_DownloadInProgress": ".match_media_response_item",
    "MatchMediaResponseItem_MatchCompleted": ".match_media_response_item",
    "MatchMediaResponseItem_MatchInProgress": ".match_media_response_item",
    "MatchMediaResponseItem_UpgradeCompleted": ".match_media_response_item",
    "MatchMediaResponseItem_UpgradeFailed": ".match_media_response_item",
    "UpgradeMediaResponseItem": ".upgrade_media_response_item",
    "UpgradeMediaResponseItem_DownloadInProgress": ".upgrade_media_response_item",
    "UpgradeMediaResponseItem_MatchCompleted": ".upgrade_media_response_item",
    "UpgradeMediaResponseItem_MatchInProgress": ".upgrade_media_response_item",
    "UpgradeMediaResponseItem_UpgradeCompleted": ".upgrade_media_response_item",
    "UpgradeMediaResponseItem_UpgradeFailed": ".upgrade_media_response_item",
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
