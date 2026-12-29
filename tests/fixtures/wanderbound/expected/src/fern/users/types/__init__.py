



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .export_data_response_item import (
        ExportDataResponseItem,
        ExportDataResponseItem_Done,
        ExportDataResponseItem_Error,
        ExportDataResponseItem_Progress,
    )
    from .process_user_response_item import (
        ProcessUserResponseItem,
        ProcessUserResponseItem_Error,
        ProcessUserResponseItem_Phase,
        ProcessUserResponseItem_SegmentsFound,
        ProcessUserResponseItem_TripStart,
    )
    from .upload_progress_response_item import (
        UploadProgressResponseItem,
        UploadProgressResponseItem_Complete,
        UploadProgressResponseItem_Error,
        UploadProgressResponseItem_Progress,
        UploadProgressResponseItem_SelectionRequired,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "ExportDataResponseItem": ".export_data_response_item",
    "ExportDataResponseItem_Done": ".export_data_response_item",
    "ExportDataResponseItem_Error": ".export_data_response_item",
    "ExportDataResponseItem_Progress": ".export_data_response_item",
    "ProcessUserResponseItem": ".process_user_response_item",
    "ProcessUserResponseItem_Error": ".process_user_response_item",
    "ProcessUserResponseItem_Phase": ".process_user_response_item",
    "ProcessUserResponseItem_SegmentsFound": ".process_user_response_item",
    "ProcessUserResponseItem_TripStart": ".process_user_response_item",
    "UploadProgressResponseItem": ".upload_progress_response_item",
    "UploadProgressResponseItem_Complete": ".upload_progress_response_item",
    "UploadProgressResponseItem_Error": ".upload_progress_response_item",
    "UploadProgressResponseItem_Progress": ".upload_progress_response_item",
    "UploadProgressResponseItem_SelectionRequired": ".upload_progress_response_item",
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
    "ExportDataResponseItem",
    "ExportDataResponseItem_Done",
    "ExportDataResponseItem_Error",
    "ExportDataResponseItem_Progress",
    "ProcessUserResponseItem",
    "ProcessUserResponseItem_Error",
    "ProcessUserResponseItem_Phase",
    "ProcessUserResponseItem_SegmentsFound",
    "ProcessUserResponseItem_TripStart",
    "UploadProgressResponseItem",
    "UploadProgressResponseItem_Complete",
    "UploadProgressResponseItem_Error",
    "UploadProgressResponseItem_Progress",
    "UploadProgressResponseItem_SelectionRequired",
]
