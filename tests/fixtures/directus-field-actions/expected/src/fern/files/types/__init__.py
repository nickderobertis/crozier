



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_file_response import CreateFileResponse
    from .get_file_response import GetFileResponse
    from .get_files_response import GetFilesResponse
    from .update_file_request_folder import UpdateFileRequestFolder
    from .update_file_response import UpdateFileResponse
    from .update_files_request_data import UpdateFilesRequestData
    from .update_files_response import UpdateFilesResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateFileResponse": ".create_file_response",
    "GetFileResponse": ".get_file_response",
    "GetFilesResponse": ".get_files_response",
    "UpdateFileRequestFolder": ".update_file_request_folder",
    "UpdateFileResponse": ".update_file_response",
    "UpdateFilesRequestData": ".update_files_request_data",
    "UpdateFilesResponse": ".update_files_response",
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
    "CreateFileResponse",
    "GetFileResponse",
    "GetFilesResponse",
    "UpdateFileRequestFolder",
    "UpdateFileResponse",
    "UpdateFilesRequestData",
    "UpdateFilesResponse",
]
