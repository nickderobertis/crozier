



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_items_demo_collection_request_body import CreateItemsDemoCollectionRequestBody
    from .create_items_demo_collection_response import CreateItemsDemoCollectionResponse
    from .create_items_directus_sync_id_map_request_body import CreateItemsDirectusSyncIdMapRequestBody
    from .create_items_directus_sync_id_map_response import CreateItemsDirectusSyncIdMapResponse
    from .delete_single_items_demo_collection_request_id import DeleteSingleItemsDemoCollectionRequestId
    from .delete_single_items_directus_sync_id_map_request_id import DeleteSingleItemsDirectusSyncIdMapRequestId
    from .read_items_demo_collection_response import ReadItemsDemoCollectionResponse
    from .read_items_directus_sync_id_map_response import ReadItemsDirectusSyncIdMapResponse
    from .read_single_items_demo_collection_request_id import ReadSingleItemsDemoCollectionRequestId
    from .read_single_items_demo_collection_response import ReadSingleItemsDemoCollectionResponse
    from .read_single_items_directus_sync_id_map_request_id import ReadSingleItemsDirectusSyncIdMapRequestId
    from .read_single_items_directus_sync_id_map_response import ReadSingleItemsDirectusSyncIdMapResponse
    from .update_items_demo_collection_request_body import UpdateItemsDemoCollectionRequestBody
    from .update_items_demo_collection_response import UpdateItemsDemoCollectionResponse
    from .update_items_directus_sync_id_map_request_body import UpdateItemsDirectusSyncIdMapRequestBody
    from .update_items_directus_sync_id_map_response import UpdateItemsDirectusSyncIdMapResponse
    from .update_single_items_demo_collection_request_id import UpdateSingleItemsDemoCollectionRequestId
    from .update_single_items_demo_collection_response import UpdateSingleItemsDemoCollectionResponse
    from .update_single_items_directus_sync_id_map_request_id import UpdateSingleItemsDirectusSyncIdMapRequestId
    from .update_single_items_directus_sync_id_map_response import UpdateSingleItemsDirectusSyncIdMapResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateItemsDemoCollectionRequestBody": ".create_items_demo_collection_request_body",
    "CreateItemsDemoCollectionResponse": ".create_items_demo_collection_response",
    "CreateItemsDirectusSyncIdMapRequestBody": ".create_items_directus_sync_id_map_request_body",
    "CreateItemsDirectusSyncIdMapResponse": ".create_items_directus_sync_id_map_response",
    "DeleteSingleItemsDemoCollectionRequestId": ".delete_single_items_demo_collection_request_id",
    "DeleteSingleItemsDirectusSyncIdMapRequestId": ".delete_single_items_directus_sync_id_map_request_id",
    "ReadItemsDemoCollectionResponse": ".read_items_demo_collection_response",
    "ReadItemsDirectusSyncIdMapResponse": ".read_items_directus_sync_id_map_response",
    "ReadSingleItemsDemoCollectionRequestId": ".read_single_items_demo_collection_request_id",
    "ReadSingleItemsDemoCollectionResponse": ".read_single_items_demo_collection_response",
    "ReadSingleItemsDirectusSyncIdMapRequestId": ".read_single_items_directus_sync_id_map_request_id",
    "ReadSingleItemsDirectusSyncIdMapResponse": ".read_single_items_directus_sync_id_map_response",
    "UpdateItemsDemoCollectionRequestBody": ".update_items_demo_collection_request_body",
    "UpdateItemsDemoCollectionResponse": ".update_items_demo_collection_response",
    "UpdateItemsDirectusSyncIdMapRequestBody": ".update_items_directus_sync_id_map_request_body",
    "UpdateItemsDirectusSyncIdMapResponse": ".update_items_directus_sync_id_map_response",
    "UpdateSingleItemsDemoCollectionRequestId": ".update_single_items_demo_collection_request_id",
    "UpdateSingleItemsDemoCollectionResponse": ".update_single_items_demo_collection_response",
    "UpdateSingleItemsDirectusSyncIdMapRequestId": ".update_single_items_directus_sync_id_map_request_id",
    "UpdateSingleItemsDirectusSyncIdMapResponse": ".update_single_items_directus_sync_id_map_response",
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
    "CreateItemsDemoCollectionRequestBody",
    "CreateItemsDemoCollectionResponse",
    "CreateItemsDirectusSyncIdMapRequestBody",
    "CreateItemsDirectusSyncIdMapResponse",
    "DeleteSingleItemsDemoCollectionRequestId",
    "DeleteSingleItemsDirectusSyncIdMapRequestId",
    "ReadItemsDemoCollectionResponse",
    "ReadItemsDirectusSyncIdMapResponse",
    "ReadSingleItemsDemoCollectionRequestId",
    "ReadSingleItemsDemoCollectionResponse",
    "ReadSingleItemsDirectusSyncIdMapRequestId",
    "ReadSingleItemsDirectusSyncIdMapResponse",
    "UpdateItemsDemoCollectionRequestBody",
    "UpdateItemsDemoCollectionResponse",
    "UpdateItemsDirectusSyncIdMapRequestBody",
    "UpdateItemsDirectusSyncIdMapResponse",
    "UpdateSingleItemsDemoCollectionRequestId",
    "UpdateSingleItemsDemoCollectionResponse",
    "UpdateSingleItemsDirectusSyncIdMapRequestId",
    "UpdateSingleItemsDirectusSyncIdMapResponse",
]
