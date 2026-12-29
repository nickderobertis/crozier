



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_days_id_prescriptions_prescription_id_request_x_admin import (
        DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin,
    )
    from .delete_days_id_request_x_admin import DeleteDaysIdRequestXAdmin
    from .get_days_request_sort_by import GetDaysRequestSortBy
    from .get_days_request_sort_order import GetDaysRequestSortOrder
    from .post_days_id_prescriptions_request_x_admin import PostDaysIdPrescriptionsRequestXAdmin
    from .post_days_request_x_admin import PostDaysRequestXAdmin
    from .put_days_id_prescriptions_reorder_request_x_admin import PutDaysIdPrescriptionsReorderRequestXAdmin
    from .put_days_id_request_x_admin import PutDaysIdRequestXAdmin
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin": ".delete_days_id_prescriptions_prescription_id_request_x_admin",
    "DeleteDaysIdRequestXAdmin": ".delete_days_id_request_x_admin",
    "GetDaysRequestSortBy": ".get_days_request_sort_by",
    "GetDaysRequestSortOrder": ".get_days_request_sort_order",
    "PostDaysIdPrescriptionsRequestXAdmin": ".post_days_id_prescriptions_request_x_admin",
    "PostDaysRequestXAdmin": ".post_days_request_x_admin",
    "PutDaysIdPrescriptionsReorderRequestXAdmin": ".put_days_id_prescriptions_reorder_request_x_admin",
    "PutDaysIdRequestXAdmin": ".put_days_id_request_x_admin",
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
    "DeleteDaysIdPrescriptionsPrescriptionIdRequestXAdmin",
    "DeleteDaysIdRequestXAdmin",
    "GetDaysRequestSortBy",
    "GetDaysRequestSortOrder",
    "PostDaysIdPrescriptionsRequestXAdmin",
    "PostDaysRequestXAdmin",
    "PutDaysIdPrescriptionsReorderRequestXAdmin",
    "PutDaysIdRequestXAdmin",
]
