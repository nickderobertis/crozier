



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_lift_max_request_type import CreateLiftMaxRequestType
    from .get_lift_maxes_id_convert_request_to_type import GetLiftMaxesIdConvertRequestToType
    from .get_users_user_id_lift_maxes_current_request_type import GetUsersUserIdLiftMaxesCurrentRequestType
    from .get_users_user_id_lift_maxes_request_sort_order import GetUsersUserIdLiftMaxesRequestSortOrder
    from .get_users_user_id_lift_maxes_request_type import GetUsersUserIdLiftMaxesRequestType
_dynamic_imports: typing.Dict[str, str] = {
    "CreateLiftMaxRequestType": ".create_lift_max_request_type",
    "GetLiftMaxesIdConvertRequestToType": ".get_lift_maxes_id_convert_request_to_type",
    "GetUsersUserIdLiftMaxesCurrentRequestType": ".get_users_user_id_lift_maxes_current_request_type",
    "GetUsersUserIdLiftMaxesRequestSortOrder": ".get_users_user_id_lift_maxes_request_sort_order",
    "GetUsersUserIdLiftMaxesRequestType": ".get_users_user_id_lift_maxes_request_type",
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
    "CreateLiftMaxRequestType",
    "GetLiftMaxesIdConvertRequestToType",
    "GetUsersUserIdLiftMaxesCurrentRequestType",
    "GetUsersUserIdLiftMaxesRequestSortOrder",
    "GetUsersUserIdLiftMaxesRequestType",
]
