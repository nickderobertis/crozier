



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_export_request_resources_item import CreateExportRequestResourcesItem
    from .create_export_response import CreateExportResponse
    from .export_manifest_request_language import ExportManifestRequestLanguage
    from .export_manifest_request_metadata import ExportManifestRequestMetadata
    from .export_manifest_request_metadata_markdown import ExportManifestRequestMetadataMarkdown
    from .export_manifest_response import ExportManifestResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateExportRequestResourcesItem": ".create_export_request_resources_item",
    "CreateExportResponse": ".create_export_response",
    "ExportManifestRequestLanguage": ".export_manifest_request_language",
    "ExportManifestRequestMetadata": ".export_manifest_request_metadata",
    "ExportManifestRequestMetadataMarkdown": ".export_manifest_request_metadata_markdown",
    "ExportManifestResponse": ".export_manifest_response",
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
    "CreateExportRequestResourcesItem",
    "CreateExportResponse",
    "ExportManifestRequestLanguage",
    "ExportManifestRequestMetadata",
    "ExportManifestRequestMetadataMarkdown",
    "ExportManifestResponse",
]
