



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_prescriptions_id_request_x_admin import DeletePrescriptionsIdRequestXAdmin
    from .get_prescriptions_request_sort_by import GetPrescriptionsRequestSortBy
    from .get_prescriptions_request_sort_order import GetPrescriptionsRequestSortOrder
    from .post_prescriptions_request_x_admin import PostPrescriptionsRequestXAdmin
    from .put_prescriptions_id_request_x_admin import PutPrescriptionsIdRequestXAdmin
_dynamic_imports: typing.Dict[str, str] = {
    "DeletePrescriptionsIdRequestXAdmin": ".delete_prescriptions_id_request_x_admin",
    "GetPrescriptionsRequestSortBy": ".get_prescriptions_request_sort_by",
    "GetPrescriptionsRequestSortOrder": ".get_prescriptions_request_sort_order",
    "PostPrescriptionsRequestXAdmin": ".post_prescriptions_request_x_admin",
    "PutPrescriptionsIdRequestXAdmin": ".put_prescriptions_id_request_x_admin",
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
    "DeletePrescriptionsIdRequestXAdmin",
    "GetPrescriptionsRequestSortBy",
    "GetPrescriptionsRequestSortOrder",
    "PostPrescriptionsRequestXAdmin",
    "PutPrescriptionsIdRequestXAdmin",
]
