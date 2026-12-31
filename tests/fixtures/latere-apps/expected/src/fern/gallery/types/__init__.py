



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .ask_for_the_gallery_request_category import AskForTheGalleryRequestCategory
    from .file_report_request_kind import FileReportRequestKind
    from .file_report_request_reason import FileReportRequestReason
    from .file_report_response import FileReportResponse
    from .read_gallery_request_category import ReadGalleryRequestCategory
_dynamic_imports: typing.Dict[str, str] = {
    "AskForTheGalleryRequestCategory": ".ask_for_the_gallery_request_category",
    "FileReportRequestKind": ".file_report_request_kind",
    "FileReportRequestReason": ".file_report_request_reason",
    "FileReportResponse": ".file_report_response",
    "ReadGalleryRequestCategory": ".read_gallery_request_category",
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
    "AskForTheGalleryRequestCategory",
    "FileReportRequestKind",
    "FileReportRequestReason",
    "FileReportResponse",
    "ReadGalleryRequestCategory",
]
