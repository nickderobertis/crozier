



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .context_vector_create_request_mode import ContextVectorCreateRequestMode
    from .raw_vector_search_request_metric import RawVectorSearchRequestMetric
    from .register_model_version_request_metric import RegisterModelVersionRequestMetric
    from .runtime_context_update_collection_request_body import RuntimeContextUpdateCollectionRequestBody
    from .update_embedding_migration_request_status import UpdateEmbeddingMigrationRequestStatus
    from .vector_configure_request_status import VectorConfigureRequestStatus
_dynamic_imports: typing.Dict[str, str] = {
    "ContextVectorCreateRequestMode": ".context_vector_create_request_mode",
    "RawVectorSearchRequestMetric": ".raw_vector_search_request_metric",
    "RegisterModelVersionRequestMetric": ".register_model_version_request_metric",
    "RuntimeContextUpdateCollectionRequestBody": ".runtime_context_update_collection_request_body",
    "UpdateEmbeddingMigrationRequestStatus": ".update_embedding_migration_request_status",
    "VectorConfigureRequestStatus": ".vector_configure_request_status",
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
    "ContextVectorCreateRequestMode",
    "RawVectorSearchRequestMetric",
    "RegisterModelVersionRequestMetric",
    "RuntimeContextUpdateCollectionRequestBody",
    "UpdateEmbeddingMigrationRequestStatus",
    "VectorConfigureRequestStatus",
]
