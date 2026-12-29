



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .album_update_hidden_headers_item import AlbumUpdateHiddenHeadersItem
    from .album_update_media_resolution_warning_preset import AlbumUpdateMediaResolutionWarningPreset
    from .boundary_adjust_handle import BoundaryAdjustHandle
    from .generate_chapters_pdf_response_item import (
        GenerateChaptersPdfResponseItem,
        GenerateChaptersPdfResponseItem_Busy,
        GenerateChaptersPdfResponseItem_Done,
        GenerateChaptersPdfResponseItem_Error,
        GenerateChaptersPdfResponseItem_Progress,
        GenerateChaptersPdfResponseItem_Queued,
    )
    from .generate_pdf_response_item import (
        GeneratePdfResponseItem,
        GeneratePdfResponseItem_Busy,
        GeneratePdfResponseItem_Done,
        GeneratePdfResponseItem_Error,
        GeneratePdfResponseItem_Progress,
        GeneratePdfResponseItem_Queued,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AlbumUpdateHiddenHeadersItem": ".album_update_hidden_headers_item",
    "AlbumUpdateMediaResolutionWarningPreset": ".album_update_media_resolution_warning_preset",
    "BoundaryAdjustHandle": ".boundary_adjust_handle",
    "GenerateChaptersPdfResponseItem": ".generate_chapters_pdf_response_item",
    "GenerateChaptersPdfResponseItem_Busy": ".generate_chapters_pdf_response_item",
    "GenerateChaptersPdfResponseItem_Done": ".generate_chapters_pdf_response_item",
    "GenerateChaptersPdfResponseItem_Error": ".generate_chapters_pdf_response_item",
    "GenerateChaptersPdfResponseItem_Progress": ".generate_chapters_pdf_response_item",
    "GenerateChaptersPdfResponseItem_Queued": ".generate_chapters_pdf_response_item",
    "GeneratePdfResponseItem": ".generate_pdf_response_item",
    "GeneratePdfResponseItem_Busy": ".generate_pdf_response_item",
    "GeneratePdfResponseItem_Done": ".generate_pdf_response_item",
    "GeneratePdfResponseItem_Error": ".generate_pdf_response_item",
    "GeneratePdfResponseItem_Progress": ".generate_pdf_response_item",
    "GeneratePdfResponseItem_Queued": ".generate_pdf_response_item",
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
    "AlbumUpdateHiddenHeadersItem",
    "AlbumUpdateMediaResolutionWarningPreset",
    "BoundaryAdjustHandle",
    "GenerateChaptersPdfResponseItem",
    "GenerateChaptersPdfResponseItem_Busy",
    "GenerateChaptersPdfResponseItem_Done",
    "GenerateChaptersPdfResponseItem_Error",
    "GenerateChaptersPdfResponseItem_Progress",
    "GenerateChaptersPdfResponseItem_Queued",
    "GeneratePdfResponseItem",
    "GeneratePdfResponseItem_Busy",
    "GeneratePdfResponseItem_Done",
    "GeneratePdfResponseItem_Error",
    "GeneratePdfResponseItem_Progress",
    "GeneratePdfResponseItem_Queued",
]
