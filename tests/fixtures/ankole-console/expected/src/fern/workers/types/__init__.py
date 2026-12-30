



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .ankole_web_worker_file_controller_delete_request_root import AnkoleWebWorkerFileControllerDeleteRequestRoot
    from .ankole_web_worker_file_controller_download_request_root import (
        AnkoleWebWorkerFileControllerDownloadRequestRoot,
    )
    from .ankole_web_worker_file_controller_index_request_root import AnkoleWebWorkerFileControllerIndexRequestRoot
    from .ankole_web_worker_file_controller_upload_request_root import AnkoleWebWorkerFileControllerUploadRequestRoot
    from .worker_file_move_request_root import WorkerFileMoveRequestRoot
_dynamic_imports: typing.Dict[str, str] = {
    "AnkoleWebWorkerFileControllerDeleteRequestRoot": ".ankole_web_worker_file_controller_delete_request_root",
    "AnkoleWebWorkerFileControllerDownloadRequestRoot": ".ankole_web_worker_file_controller_download_request_root",
    "AnkoleWebWorkerFileControllerIndexRequestRoot": ".ankole_web_worker_file_controller_index_request_root",
    "AnkoleWebWorkerFileControllerUploadRequestRoot": ".ankole_web_worker_file_controller_upload_request_root",
    "WorkerFileMoveRequestRoot": ".worker_file_move_request_root",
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
    "AnkoleWebWorkerFileControllerDeleteRequestRoot",
    "AnkoleWebWorkerFileControllerDownloadRequestRoot",
    "AnkoleWebWorkerFileControllerIndexRequestRoot",
    "AnkoleWebWorkerFileControllerUploadRequestRoot",
    "WorkerFileMoveRequestRoot",
]
