



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_vector_store_request_chunking_strategy import (
        CreateVectorStoreRequestChunkingStrategy,
        CreateVectorStoreRequestChunkingStrategy_Auto,
        CreateVectorStoreRequestChunkingStrategy_Static,
    )
    from .list_files_in_vector_store_batch_request_filter import ListFilesInVectorStoreBatchRequestFilter
    from .list_files_in_vector_store_batch_request_order import ListFilesInVectorStoreBatchRequestOrder
    from .list_vector_store_files_request_filter import ListVectorStoreFilesRequestFilter
    from .list_vector_store_files_request_order import ListVectorStoreFilesRequestOrder
    from .list_vector_stores_request_order import ListVectorStoresRequestOrder
    from .update_vector_store_request_expires_after import UpdateVectorStoreRequestExpiresAfter
    from .update_vector_store_request_expires_after_anchor import UpdateVectorStoreRequestExpiresAfterAnchor
_dynamic_imports: typing.Dict[str, str] = {
    "CreateVectorStoreRequestChunkingStrategy": ".create_vector_store_request_chunking_strategy",
    "CreateVectorStoreRequestChunkingStrategy_Auto": ".create_vector_store_request_chunking_strategy",
    "CreateVectorStoreRequestChunkingStrategy_Static": ".create_vector_store_request_chunking_strategy",
    "ListFilesInVectorStoreBatchRequestFilter": ".list_files_in_vector_store_batch_request_filter",
    "ListFilesInVectorStoreBatchRequestOrder": ".list_files_in_vector_store_batch_request_order",
    "ListVectorStoreFilesRequestFilter": ".list_vector_store_files_request_filter",
    "ListVectorStoreFilesRequestOrder": ".list_vector_store_files_request_order",
    "ListVectorStoresRequestOrder": ".list_vector_stores_request_order",
    "UpdateVectorStoreRequestExpiresAfter": ".update_vector_store_request_expires_after",
    "UpdateVectorStoreRequestExpiresAfterAnchor": ".update_vector_store_request_expires_after_anchor",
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
    "CreateVectorStoreRequestChunkingStrategy",
    "CreateVectorStoreRequestChunkingStrategy_Auto",
    "CreateVectorStoreRequestChunkingStrategy_Static",
    "ListFilesInVectorStoreBatchRequestFilter",
    "ListFilesInVectorStoreBatchRequestOrder",
    "ListVectorStoreFilesRequestFilter",
    "ListVectorStoreFilesRequestOrder",
    "ListVectorStoresRequestOrder",
    "UpdateVectorStoreRequestExpiresAfter",
    "UpdateVectorStoreRequestExpiresAfterAnchor",
]
