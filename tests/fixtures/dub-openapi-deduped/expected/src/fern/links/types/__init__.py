



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bulk_create_links_request_item import BulkCreateLinksRequestItem
    from .bulk_create_links_request_item_tag_ids import BulkCreateLinksRequestItemTagIds
    from .bulk_create_links_request_item_tag_names import BulkCreateLinksRequestItemTagNames
    from .bulk_delete_links_response import BulkDeleteLinksResponse
    from .bulk_update_links_request_data import BulkUpdateLinksRequestData
    from .bulk_update_links_request_data_tag_ids import BulkUpdateLinksRequestDataTagIds
    from .bulk_update_links_request_data_tag_names import BulkUpdateLinksRequestDataTagNames
    from .create_link_request_tag_ids import CreateLinkRequestTagIds
    from .create_link_request_tag_names import CreateLinkRequestTagNames
    from .delete_link_response import DeleteLinkResponse
    from .get_links_request_sort import GetLinksRequestSort
    from .update_link_request_tag_ids import UpdateLinkRequestTagIds
    from .update_link_request_tag_names import UpdateLinkRequestTagNames
    from .upsert_link_request_tag_ids import UpsertLinkRequestTagIds
    from .upsert_link_request_tag_names import UpsertLinkRequestTagNames
_dynamic_imports: typing.Dict[str, str] = {
    "BulkCreateLinksRequestItem": ".bulk_create_links_request_item",
    "BulkCreateLinksRequestItemTagIds": ".bulk_create_links_request_item_tag_ids",
    "BulkCreateLinksRequestItemTagNames": ".bulk_create_links_request_item_tag_names",
    "BulkDeleteLinksResponse": ".bulk_delete_links_response",
    "BulkUpdateLinksRequestData": ".bulk_update_links_request_data",
    "BulkUpdateLinksRequestDataTagIds": ".bulk_update_links_request_data_tag_ids",
    "BulkUpdateLinksRequestDataTagNames": ".bulk_update_links_request_data_tag_names",
    "CreateLinkRequestTagIds": ".create_link_request_tag_ids",
    "CreateLinkRequestTagNames": ".create_link_request_tag_names",
    "DeleteLinkResponse": ".delete_link_response",
    "GetLinksRequestSort": ".get_links_request_sort",
    "UpdateLinkRequestTagIds": ".update_link_request_tag_ids",
    "UpdateLinkRequestTagNames": ".update_link_request_tag_names",
    "UpsertLinkRequestTagIds": ".upsert_link_request_tag_ids",
    "UpsertLinkRequestTagNames": ".upsert_link_request_tag_names",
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
    "BulkCreateLinksRequestItem",
    "BulkCreateLinksRequestItemTagIds",
    "BulkCreateLinksRequestItemTagNames",
    "BulkDeleteLinksResponse",
    "BulkUpdateLinksRequestData",
    "BulkUpdateLinksRequestDataTagIds",
    "BulkUpdateLinksRequestDataTagNames",
    "CreateLinkRequestTagIds",
    "CreateLinkRequestTagNames",
    "DeleteLinkResponse",
    "GetLinksRequestSort",
    "UpdateLinkRequestTagIds",
    "UpdateLinkRequestTagNames",
    "UpsertLinkRequestTagIds",
    "UpsertLinkRequestTagNames",
]
