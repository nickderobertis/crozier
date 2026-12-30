



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_watch_events_response import GetWatchEventsResponse
    from .list_folders_response import ListFoldersResponse
    from .pick_folder_response import PickFolderResponse
    from .remove_folder_response import RemoveFolderResponse
    from .set_folder_kind_response import SetFolderKindResponse
    from .set_folder_watch_response import SetFolderWatchResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetWatchEventsResponse": ".get_watch_events_response",
    "ListFoldersResponse": ".list_folders_response",
    "PickFolderResponse": ".pick_folder_response",
    "RemoveFolderResponse": ".remove_folder_response",
    "SetFolderKindResponse": ".set_folder_kind_response",
    "SetFolderWatchResponse": ".set_folder_watch_response",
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
    "GetWatchEventsResponse",
    "ListFoldersResponse",
    "PickFolderResponse",
    "RemoveFolderResponse",
    "SetFolderKindResponse",
    "SetFolderWatchResponse",
]
