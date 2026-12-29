



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AlbumUpdateHiddenHeadersItem,
        AlbumUpdateMediaResolutionWarningPreset,
        BoundaryAdjustHandle,
        GenerateChaptersPdfResponseItem,
        GenerateChaptersPdfResponseItem_Busy,
        GenerateChaptersPdfResponseItem_Done,
        GenerateChaptersPdfResponseItem_Error,
        GenerateChaptersPdfResponseItem_Progress,
        GenerateChaptersPdfResponseItem_Queued,
        GeneratePdfResponseItem,
        GeneratePdfResponseItem_Busy,
        GeneratePdfResponseItem_Done,
        GeneratePdfResponseItem_Error,
        GeneratePdfResponseItem_Progress,
        GeneratePdfResponseItem_Queued,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AlbumUpdateHiddenHeadersItem": ".types",
    "AlbumUpdateMediaResolutionWarningPreset": ".types",
    "BoundaryAdjustHandle": ".types",
    "GenerateChaptersPdfResponseItem": ".types",
    "GenerateChaptersPdfResponseItem_Busy": ".types",
    "GenerateChaptersPdfResponseItem_Done": ".types",
    "GenerateChaptersPdfResponseItem_Error": ".types",
    "GenerateChaptersPdfResponseItem_Progress": ".types",
    "GenerateChaptersPdfResponseItem_Queued": ".types",
    "GeneratePdfResponseItem": ".types",
    "GeneratePdfResponseItem_Busy": ".types",
    "GeneratePdfResponseItem_Done": ".types",
    "GeneratePdfResponseItem_Error": ".types",
    "GeneratePdfResponseItem_Progress": ".types",
    "GeneratePdfResponseItem_Queued": ".types",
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
