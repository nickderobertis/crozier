



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_weeks_id_days_day_id_request_x_admin import DeleteWeeksIdDaysDayIdRequestXAdmin
    from .delete_weeks_id_request_x_admin import DeleteWeeksIdRequestXAdmin
    from .get_weeks_request_sort_by import GetWeeksRequestSortBy
    from .get_weeks_request_sort_order import GetWeeksRequestSortOrder
    from .post_weeks_id_days_request_x_admin import PostWeeksIdDaysRequestXAdmin
    from .post_weeks_request_x_admin import PostWeeksRequestXAdmin
    from .put_weeks_id_request_x_admin import PutWeeksIdRequestXAdmin
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteWeeksIdDaysDayIdRequestXAdmin": ".delete_weeks_id_days_day_id_request_x_admin",
    "DeleteWeeksIdRequestXAdmin": ".delete_weeks_id_request_x_admin",
    "GetWeeksRequestSortBy": ".get_weeks_request_sort_by",
    "GetWeeksRequestSortOrder": ".get_weeks_request_sort_order",
    "PostWeeksIdDaysRequestXAdmin": ".post_weeks_id_days_request_x_admin",
    "PostWeeksRequestXAdmin": ".post_weeks_request_x_admin",
    "PutWeeksIdRequestXAdmin": ".put_weeks_id_request_x_admin",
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
    "DeleteWeeksIdDaysDayIdRequestXAdmin",
    "DeleteWeeksIdRequestXAdmin",
    "GetWeeksRequestSortBy",
    "GetWeeksRequestSortOrder",
    "PostWeeksIdDaysRequestXAdmin",
    "PostWeeksRequestXAdmin",
    "PutWeeksIdRequestXAdmin",
]
