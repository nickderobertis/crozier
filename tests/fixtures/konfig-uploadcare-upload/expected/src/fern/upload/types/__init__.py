



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .base_upload_response import BaseUploadResponse
    from .from_url_upload_request_check_url_duplicates import FromUrlUploadRequestCheckUrlDuplicates
    from .from_url_upload_request_save_url_duplicates import FromUrlUploadRequestSaveUrlDuplicates
    from .from_url_upload_response import FromUrlUploadResponse
    from .from_url_upload_status_response import FromUrlUploadStatusResponse
    from .multipart_file_upload_start_response import MultipartFileUploadStartResponse
_dynamic_imports: typing.Dict[str, str] = {
    "BaseUploadResponse": ".base_upload_response",
    "FromUrlUploadRequestCheckUrlDuplicates": ".from_url_upload_request_check_url_duplicates",
    "FromUrlUploadRequestSaveUrlDuplicates": ".from_url_upload_request_save_url_duplicates",
    "FromUrlUploadResponse": ".from_url_upload_response",
    "FromUrlUploadStatusResponse": ".from_url_upload_status_response",
    "MultipartFileUploadStartResponse": ".multipart_file_upload_start_response",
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
    "BaseUploadResponse",
    "FromUrlUploadRequestCheckUrlDuplicates",
    "FromUrlUploadRequestSaveUrlDuplicates",
    "FromUrlUploadResponse",
    "FromUrlUploadStatusResponse",
    "MultipartFileUploadStartResponse",
]
