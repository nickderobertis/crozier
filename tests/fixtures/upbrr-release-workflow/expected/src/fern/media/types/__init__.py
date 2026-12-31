



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_workflow_media_request_media import DeleteWorkflowMediaRequestMedia
    from .remove_workflow_hosted_images_request_media import RemoveWorkflowHostedImagesRequestMedia
    from .reorder_workflow_media_request_media import ReorderWorkflowMediaRequestMedia
    from .retry_workflow_image_host_request_media import RetryWorkflowImageHostRequestMedia
    from .select_workflow_media_request_media import SelectWorkflowMediaRequestMedia
    from .upload_workflow_images_request_media import UploadWorkflowImagesRequestMedia
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteWorkflowMediaRequestMedia": ".delete_workflow_media_request_media",
    "RemoveWorkflowHostedImagesRequestMedia": ".remove_workflow_hosted_images_request_media",
    "ReorderWorkflowMediaRequestMedia": ".reorder_workflow_media_request_media",
    "RetryWorkflowImageHostRequestMedia": ".retry_workflow_image_host_request_media",
    "SelectWorkflowMediaRequestMedia": ".select_workflow_media_request_media",
    "UploadWorkflowImagesRequestMedia": ".upload_workflow_images_request_media",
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
    "DeleteWorkflowMediaRequestMedia",
    "RemoveWorkflowHostedImagesRequestMedia",
    "ReorderWorkflowMediaRequestMedia",
    "RetryWorkflowImageHostRequestMedia",
    "SelectWorkflowMediaRequestMedia",
    "UploadWorkflowImagesRequestMedia",
]
