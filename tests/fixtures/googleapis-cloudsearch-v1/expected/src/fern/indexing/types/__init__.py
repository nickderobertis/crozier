



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .cloudsearch_indexing_datasources_delete_schema_request_alt import (
        CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt,
    )
    from .cloudsearch_indexing_datasources_delete_schema_request_xgafv import (
        CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_get_schema_request_alt import (
        CloudsearchIndexingDatasourcesGetSchemaRequestAlt,
    )
    from .cloudsearch_indexing_datasources_get_schema_request_xgafv import (
        CloudsearchIndexingDatasourcesGetSchemaRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_delete_queue_items_request_alt import (
        CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_delete_queue_items_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_delete_request_alt import (
        CloudsearchIndexingDatasourcesItemsDeleteRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_delete_request_mode import (
        CloudsearchIndexingDatasourcesItemsDeleteRequestMode,
    )
    from .cloudsearch_indexing_datasources_items_delete_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_get_request_alt import CloudsearchIndexingDatasourcesItemsGetRequestAlt
    from .cloudsearch_indexing_datasources_items_get_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsGetRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_index_request_alt import (
        CloudsearchIndexingDatasourcesItemsIndexRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_index_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsIndexRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_list_request_alt import (
        CloudsearchIndexingDatasourcesItemsListRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_list_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsListRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_poll_request_alt import (
        CloudsearchIndexingDatasourcesItemsPollRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_poll_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsPollRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_push_request_alt import (
        CloudsearchIndexingDatasourcesItemsPushRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_push_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsPushRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_unreserve_request_alt import (
        CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_unreserve_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_items_upload_request_alt import (
        CloudsearchIndexingDatasourcesItemsUploadRequestAlt,
    )
    from .cloudsearch_indexing_datasources_items_upload_request_xgafv import (
        CloudsearchIndexingDatasourcesItemsUploadRequestXgafv,
    )
    from .cloudsearch_indexing_datasources_update_schema_request_alt import (
        CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt,
    )
    from .cloudsearch_indexing_datasources_update_schema_request_xgafv import (
        CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv,
    )
    from .index_item_request_mode import IndexItemRequestMode
    from .poll_items_request_status_codes_item import PollItemsRequestStatusCodesItem
_dynamic_imports: typing.Dict[str, str] = {
    "CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt": ".cloudsearch_indexing_datasources_delete_schema_request_alt",
    "CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv": ".cloudsearch_indexing_datasources_delete_schema_request_xgafv",
    "CloudsearchIndexingDatasourcesGetSchemaRequestAlt": ".cloudsearch_indexing_datasources_get_schema_request_alt",
    "CloudsearchIndexingDatasourcesGetSchemaRequestXgafv": ".cloudsearch_indexing_datasources_get_schema_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt": ".cloudsearch_indexing_datasources_items_delete_queue_items_request_alt",
    "CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv": ".cloudsearch_indexing_datasources_items_delete_queue_items_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestAlt": ".cloudsearch_indexing_datasources_items_delete_request_alt",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestMode": ".cloudsearch_indexing_datasources_items_delete_request_mode",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv": ".cloudsearch_indexing_datasources_items_delete_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsGetRequestAlt": ".cloudsearch_indexing_datasources_items_get_request_alt",
    "CloudsearchIndexingDatasourcesItemsGetRequestXgafv": ".cloudsearch_indexing_datasources_items_get_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsIndexRequestAlt": ".cloudsearch_indexing_datasources_items_index_request_alt",
    "CloudsearchIndexingDatasourcesItemsIndexRequestXgafv": ".cloudsearch_indexing_datasources_items_index_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsListRequestAlt": ".cloudsearch_indexing_datasources_items_list_request_alt",
    "CloudsearchIndexingDatasourcesItemsListRequestXgafv": ".cloudsearch_indexing_datasources_items_list_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsPollRequestAlt": ".cloudsearch_indexing_datasources_items_poll_request_alt",
    "CloudsearchIndexingDatasourcesItemsPollRequestXgafv": ".cloudsearch_indexing_datasources_items_poll_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsPushRequestAlt": ".cloudsearch_indexing_datasources_items_push_request_alt",
    "CloudsearchIndexingDatasourcesItemsPushRequestXgafv": ".cloudsearch_indexing_datasources_items_push_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt": ".cloudsearch_indexing_datasources_items_unreserve_request_alt",
    "CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv": ".cloudsearch_indexing_datasources_items_unreserve_request_xgafv",
    "CloudsearchIndexingDatasourcesItemsUploadRequestAlt": ".cloudsearch_indexing_datasources_items_upload_request_alt",
    "CloudsearchIndexingDatasourcesItemsUploadRequestXgafv": ".cloudsearch_indexing_datasources_items_upload_request_xgafv",
    "CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt": ".cloudsearch_indexing_datasources_update_schema_request_alt",
    "CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv": ".cloudsearch_indexing_datasources_update_schema_request_xgafv",
    "IndexItemRequestMode": ".index_item_request_mode",
    "PollItemsRequestStatusCodesItem": ".poll_items_request_status_codes_item",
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
    "CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt",
    "CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv",
    "CloudsearchIndexingDatasourcesGetSchemaRequestAlt",
    "CloudsearchIndexingDatasourcesGetSchemaRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt",
    "CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestAlt",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestMode",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsGetRequestAlt",
    "CloudsearchIndexingDatasourcesItemsGetRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsIndexRequestAlt",
    "CloudsearchIndexingDatasourcesItemsIndexRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsListRequestAlt",
    "CloudsearchIndexingDatasourcesItemsListRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsPollRequestAlt",
    "CloudsearchIndexingDatasourcesItemsPollRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsPushRequestAlt",
    "CloudsearchIndexingDatasourcesItemsPushRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt",
    "CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv",
    "CloudsearchIndexingDatasourcesItemsUploadRequestAlt",
    "CloudsearchIndexingDatasourcesItemsUploadRequestXgafv",
    "CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt",
    "CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv",
    "IndexItemRequestMode",
    "PollItemsRequestStatusCodesItem",
]
