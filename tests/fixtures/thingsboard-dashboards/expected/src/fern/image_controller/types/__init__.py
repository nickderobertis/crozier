



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_image_request_type import DeleteImageRequestType
    from .download_image_preview_request_type import DownloadImagePreviewRequestType
    from .download_image_request_type import DownloadImageRequestType
    from .export_image_request_type import ExportImageRequestType
    from .get_image_info_request_type import GetImageInfoRequestType
    from .get_images_request_image_sub_type import GetImagesRequestImageSubType
    from .get_images_request_sort_order import GetImagesRequestSortOrder
    from .get_images_request_sort_property import GetImagesRequestSortProperty
    from .update_image_info_request_type import UpdateImageInfoRequestType
    from .update_image_public_status_request_type import UpdateImagePublicStatusRequestType
    from .update_image_request_type import UpdateImageRequestType
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteImageRequestType": ".delete_image_request_type",
    "DownloadImagePreviewRequestType": ".download_image_preview_request_type",
    "DownloadImageRequestType": ".download_image_request_type",
    "ExportImageRequestType": ".export_image_request_type",
    "GetImageInfoRequestType": ".get_image_info_request_type",
    "GetImagesRequestImageSubType": ".get_images_request_image_sub_type",
    "GetImagesRequestSortOrder": ".get_images_request_sort_order",
    "GetImagesRequestSortProperty": ".get_images_request_sort_property",
    "UpdateImageInfoRequestType": ".update_image_info_request_type",
    "UpdateImagePublicStatusRequestType": ".update_image_public_status_request_type",
    "UpdateImageRequestType": ".update_image_request_type",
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
    "DeleteImageRequestType",
    "DownloadImagePreviewRequestType",
    "DownloadImageRequestType",
    "ExportImageRequestType",
    "GetImageInfoRequestType",
    "GetImagesRequestImageSubType",
    "GetImagesRequestSortOrder",
    "GetImagesRequestSortProperty",
    "UpdateImageInfoRequestType",
    "UpdateImagePublicStatusRequestType",
    "UpdateImageRequestType",
]
