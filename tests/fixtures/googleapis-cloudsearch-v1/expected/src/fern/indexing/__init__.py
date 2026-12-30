



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt,
        CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv,
        CloudsearchIndexingDatasourcesGetSchemaRequestAlt,
        CloudsearchIndexingDatasourcesGetSchemaRequestXgafv,
        CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt,
        CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv,
        CloudsearchIndexingDatasourcesItemsDeleteRequestAlt,
        CloudsearchIndexingDatasourcesItemsDeleteRequestMode,
        CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv,
        CloudsearchIndexingDatasourcesItemsGetRequestAlt,
        CloudsearchIndexingDatasourcesItemsGetRequestXgafv,
        CloudsearchIndexingDatasourcesItemsIndexRequestAlt,
        CloudsearchIndexingDatasourcesItemsIndexRequestXgafv,
        CloudsearchIndexingDatasourcesItemsListRequestAlt,
        CloudsearchIndexingDatasourcesItemsListRequestXgafv,
        CloudsearchIndexingDatasourcesItemsPollRequestAlt,
        CloudsearchIndexingDatasourcesItemsPollRequestXgafv,
        CloudsearchIndexingDatasourcesItemsPushRequestAlt,
        CloudsearchIndexingDatasourcesItemsPushRequestXgafv,
        CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt,
        CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv,
        CloudsearchIndexingDatasourcesItemsUploadRequestAlt,
        CloudsearchIndexingDatasourcesItemsUploadRequestXgafv,
        CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt,
        CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv,
        IndexItemRequestMode,
        PollItemsRequestStatusCodesItem,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "CloudsearchIndexingDatasourcesDeleteSchemaRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesDeleteSchemaRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesGetSchemaRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesGetSchemaRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsDeleteQueueItemsRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestMode": ".types",
    "CloudsearchIndexingDatasourcesItemsDeleteRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsGetRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsGetRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsIndexRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsIndexRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsListRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsListRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsPollRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsPollRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsPushRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsPushRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsUnreserveRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsUnreserveRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesItemsUploadRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesItemsUploadRequestXgafv": ".types",
    "CloudsearchIndexingDatasourcesUpdateSchemaRequestAlt": ".types",
    "CloudsearchIndexingDatasourcesUpdateSchemaRequestXgafv": ".types",
    "IndexItemRequestMode": ".types",
    "PollItemsRequestStatusCodesItem": ".types",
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
