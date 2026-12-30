



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_address_response import CreateAddressResponse
    from .create_address_response_status import CreateAddressResponseStatus
    from .get_address_response import GetAddressResponse
    from .get_address_response_status import GetAddressResponseStatus
    from .update_response import UpdateResponse
    from .update_response_status import UpdateResponseStatus
_dynamic_imports: typing.Dict[str, str] = {
    "CreateAddressResponse": ".create_address_response",
    "CreateAddressResponseStatus": ".create_address_response_status",
    "GetAddressResponse": ".get_address_response",
    "GetAddressResponseStatus": ".get_address_response_status",
    "UpdateResponse": ".update_response",
    "UpdateResponseStatus": ".update_response_status",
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
    "CreateAddressResponse",
    "CreateAddressResponseStatus",
    "GetAddressResponse",
    "GetAddressResponseStatus",
    "UpdateResponse",
    "UpdateResponseStatus",
]
