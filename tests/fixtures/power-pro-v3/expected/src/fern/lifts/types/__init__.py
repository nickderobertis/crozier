



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_lifts_id_request_x_admin import DeleteLiftsIdRequestXAdmin
    from .get_lifts_request_sort_by import GetLiftsRequestSortBy
    from .get_lifts_request_sort_order import GetLiftsRequestSortOrder
    from .post_lifts_request_x_admin import PostLiftsRequestXAdmin
    from .put_lifts_id_request_x_admin import PutLiftsIdRequestXAdmin
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteLiftsIdRequestXAdmin": ".delete_lifts_id_request_x_admin",
    "GetLiftsRequestSortBy": ".get_lifts_request_sort_by",
    "GetLiftsRequestSortOrder": ".get_lifts_request_sort_order",
    "PostLiftsRequestXAdmin": ".post_lifts_request_x_admin",
    "PutLiftsIdRequestXAdmin": ".put_lifts_id_request_x_admin",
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
    "DeleteLiftsIdRequestXAdmin",
    "GetLiftsRequestSortBy",
    "GetLiftsRequestSortOrder",
    "PostLiftsRequestXAdmin",
    "PutLiftsIdRequestXAdmin",
]
