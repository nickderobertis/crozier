



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_collection_response import CreateCollectionResponse
    from .get_collection_response import GetCollectionResponse
    from .get_collections_response import GetCollectionsResponse
    from .update_collection_request_meta import UpdateCollectionRequestMeta
    from .update_collection_response import UpdateCollectionResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateCollectionResponse": ".create_collection_response",
    "GetCollectionResponse": ".get_collection_response",
    "GetCollectionsResponse": ".get_collections_response",
    "UpdateCollectionRequestMeta": ".update_collection_request_meta",
    "UpdateCollectionResponse": ".update_collection_response",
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
    "CreateCollectionResponse",
    "GetCollectionResponse",
    "GetCollectionsResponse",
    "UpdateCollectionRequestMeta",
    "UpdateCollectionResponse",
]
