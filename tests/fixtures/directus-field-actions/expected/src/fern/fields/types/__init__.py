



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_field_request_meta import CreateFieldRequestMeta
    from .create_field_request_meta_width import CreateFieldRequestMetaWidth
    from .create_field_request_schema import CreateFieldRequestSchema
    from .create_field_response import CreateFieldResponse
    from .get_collection_field_response import GetCollectionFieldResponse
    from .get_collection_fields_response import GetCollectionFieldsResponse
    from .get_fields_response import GetFieldsResponse
    from .update_field_request_meta import UpdateFieldRequestMeta
    from .update_field_request_meta_width import UpdateFieldRequestMetaWidth
    from .update_field_request_schema import UpdateFieldRequestSchema
    from .update_field_response import UpdateFieldResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateFieldRequestMeta": ".create_field_request_meta",
    "CreateFieldRequestMetaWidth": ".create_field_request_meta_width",
    "CreateFieldRequestSchema": ".create_field_request_schema",
    "CreateFieldResponse": ".create_field_response",
    "GetCollectionFieldResponse": ".get_collection_field_response",
    "GetCollectionFieldsResponse": ".get_collection_fields_response",
    "GetFieldsResponse": ".get_fields_response",
    "UpdateFieldRequestMeta": ".update_field_request_meta",
    "UpdateFieldRequestMetaWidth": ".update_field_request_meta_width",
    "UpdateFieldRequestSchema": ".update_field_request_schema",
    "UpdateFieldResponse": ".update_field_response",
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
    "CreateFieldRequestMeta",
    "CreateFieldRequestMetaWidth",
    "CreateFieldRequestSchema",
    "CreateFieldResponse",
    "GetCollectionFieldResponse",
    "GetCollectionFieldsResponse",
    "GetFieldsResponse",
    "UpdateFieldRequestMeta",
    "UpdateFieldRequestMetaWidth",
    "UpdateFieldRequestSchema",
    "UpdateFieldResponse",
]
