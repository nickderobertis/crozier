



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_folder_response import CreateFolderResponse
    from .get_folder_response import GetFolderResponse
    from .get_folders_response import GetFoldersResponse
    from .update_folder_response import UpdateFolderResponse
    from .update_folders_request_data import UpdateFoldersRequestData
    from .update_folders_response import UpdateFoldersResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateFolderResponse": ".create_folder_response",
    "GetFolderResponse": ".get_folder_response",
    "GetFoldersResponse": ".get_folders_response",
    "UpdateFolderResponse": ".update_folder_response",
    "UpdateFoldersRequestData": ".update_folders_request_data",
    "UpdateFoldersResponse": ".update_folders_response",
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
    "CreateFolderResponse",
    "GetFolderResponse",
    "GetFoldersResponse",
    "UpdateFolderResponse",
    "UpdateFoldersRequestData",
    "UpdateFoldersResponse",
]
