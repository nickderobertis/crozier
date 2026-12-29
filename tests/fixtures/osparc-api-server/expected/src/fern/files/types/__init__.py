



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .body_abort_multipart_upload_v0files_file_id_abort_post_client_file import (
        BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile,
    )
    from .body_complete_multipart_upload_v0files_file_id_complete_post_client_file import (
        BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile,
    )
    from .get_upload_links_v0files_content_post_request import GetUploadLinksV0FilesContentPostRequest
_dynamic_imports: typing.Dict[str, str] = {
    "BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile": ".body_abort_multipart_upload_v0files_file_id_abort_post_client_file",
    "BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile": ".body_complete_multipart_upload_v0files_file_id_complete_post_client_file",
    "GetUploadLinksV0FilesContentPostRequest": ".get_upload_links_v0files_content_post_request",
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
    "BodyAbortMultipartUploadV0FilesFileIdAbortPostClientFile",
    "BodyCompleteMultipartUploadV0FilesFileIdCompletePostClientFile",
    "GetUploadLinksV0FilesContentPostRequest",
]
