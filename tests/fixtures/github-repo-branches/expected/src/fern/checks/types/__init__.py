



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .remove_status_check_contexts_request_body import RemoveStatusCheckContextsRequestBody
    from .remove_status_check_contexts_request_body_contexts import RemoveStatusCheckContextsRequestBodyContexts
    from .set_status_check_contexts_request_body import SetStatusCheckContextsRequestBody
    from .set_status_check_contexts_request_body_contexts import SetStatusCheckContextsRequestBodyContexts
    from .update_status_check_protection_request_checks_item import UpdateStatusCheckProtectionRequestChecksItem
_dynamic_imports: typing.Dict[str, str] = {
    "RemoveStatusCheckContextsRequestBody": ".remove_status_check_contexts_request_body",
    "RemoveStatusCheckContextsRequestBodyContexts": ".remove_status_check_contexts_request_body_contexts",
    "SetStatusCheckContextsRequestBody": ".set_status_check_contexts_request_body",
    "SetStatusCheckContextsRequestBodyContexts": ".set_status_check_contexts_request_body_contexts",
    "UpdateStatusCheckProtectionRequestChecksItem": ".update_status_check_protection_request_checks_item",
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
    "RemoveStatusCheckContextsRequestBody",
    "RemoveStatusCheckContextsRequestBodyContexts",
    "SetStatusCheckContextsRequestBody",
    "SetStatusCheckContextsRequestBodyContexts",
    "UpdateStatusCheckProtectionRequestChecksItem",
]
