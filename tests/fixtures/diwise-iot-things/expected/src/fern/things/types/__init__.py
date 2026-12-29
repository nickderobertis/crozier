



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_things_id_request_distinct import GetThingsIdRequestDistinct
    from .get_things_id_request_op import GetThingsIdRequestOp
    from .get_things_id_request_options import GetThingsIdRequestOptions
    from .get_things_id_request_timerel import GetThingsIdRequestTimerel
    from .get_things_id_request_timeunit import GetThingsIdRequestTimeunit
    from .get_things_request_op import GetThingsRequestOp
    from .get_things_response import GetThingsResponse
    from .get_things_values_request_distinct import GetThingsValuesRequestDistinct
    from .get_things_values_request_op import GetThingsValuesRequestOp
    from .get_things_values_request_options import GetThingsValuesRequestOptions
    from .get_things_values_request_timerel import GetThingsValuesRequestTimerel
    from .get_things_values_request_timeunit import GetThingsValuesRequestTimeunit
    from .get_things_values_response import GetThingsValuesResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetThingsIdRequestDistinct": ".get_things_id_request_distinct",
    "GetThingsIdRequestOp": ".get_things_id_request_op",
    "GetThingsIdRequestOptions": ".get_things_id_request_options",
    "GetThingsIdRequestTimerel": ".get_things_id_request_timerel",
    "GetThingsIdRequestTimeunit": ".get_things_id_request_timeunit",
    "GetThingsRequestOp": ".get_things_request_op",
    "GetThingsResponse": ".get_things_response",
    "GetThingsValuesRequestDistinct": ".get_things_values_request_distinct",
    "GetThingsValuesRequestOp": ".get_things_values_request_op",
    "GetThingsValuesRequestOptions": ".get_things_values_request_options",
    "GetThingsValuesRequestTimerel": ".get_things_values_request_timerel",
    "GetThingsValuesRequestTimeunit": ".get_things_values_request_timeunit",
    "GetThingsValuesResponse": ".get_things_values_response",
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
    "GetThingsIdRequestDistinct",
    "GetThingsIdRequestOp",
    "GetThingsIdRequestOptions",
    "GetThingsIdRequestTimerel",
    "GetThingsIdRequestTimeunit",
    "GetThingsRequestOp",
    "GetThingsResponse",
    "GetThingsValuesRequestDistinct",
    "GetThingsValuesRequestOp",
    "GetThingsValuesRequestOptions",
    "GetThingsValuesRequestTimerel",
    "GetThingsValuesRequestTimeunit",
    "GetThingsValuesResponse",
]
