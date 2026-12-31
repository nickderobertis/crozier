



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_operation_response import CreateOperationResponse
    from .get_operation_response import GetOperationResponse
    from .get_operations_response import GetOperationsResponse
    from .update_operation_response import UpdateOperationResponse
    from .update_operations_response import UpdateOperationsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateOperationResponse": ".create_operation_response",
    "GetOperationResponse": ".get_operation_response",
    "GetOperationsResponse": ".get_operations_response",
    "UpdateOperationResponse": ".update_operation_response",
    "UpdateOperationsResponse": ".update_operations_response",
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
    "CreateOperationResponse",
    "GetOperationResponse",
    "GetOperationsResponse",
    "UpdateOperationResponse",
    "UpdateOperationsResponse",
]
