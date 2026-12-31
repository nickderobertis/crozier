



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_v2core_employees_id_terminate_request_termination_reason_type import (
        PostV2CoreEmployeesIdTerminateRequestTerminationReasonType,
    )
    from .post_v2core_employees_request_gender import PostV2CoreEmployeesRequestGender
    from .post_v2core_employees_request_identifier_type import PostV2CoreEmployeesRequestIdentifierType
    from .post_v2core_employees_request_role import PostV2CoreEmployeesRequestRole
    from .put_v2core_employees_id_request_gender import PutV2CoreEmployeesIdRequestGender
    from .put_v2core_employees_id_request_identifier_type import PutV2CoreEmployeesIdRequestIdentifierType
    from .put_v2core_employees_id_request_role import PutV2CoreEmployeesIdRequestRole
_dynamic_imports: typing.Dict[str, str] = {
    "PostV2CoreEmployeesIdTerminateRequestTerminationReasonType": ".post_v2core_employees_id_terminate_request_termination_reason_type",
    "PostV2CoreEmployeesRequestGender": ".post_v2core_employees_request_gender",
    "PostV2CoreEmployeesRequestIdentifierType": ".post_v2core_employees_request_identifier_type",
    "PostV2CoreEmployeesRequestRole": ".post_v2core_employees_request_role",
    "PutV2CoreEmployeesIdRequestGender": ".put_v2core_employees_id_request_gender",
    "PutV2CoreEmployeesIdRequestIdentifierType": ".put_v2core_employees_id_request_identifier_type",
    "PutV2CoreEmployeesIdRequestRole": ".put_v2core_employees_id_request_role",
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
    "PostV2CoreEmployeesIdTerminateRequestTerminationReasonType",
    "PostV2CoreEmployeesRequestGender",
    "PostV2CoreEmployeesRequestIdentifierType",
    "PostV2CoreEmployeesRequestRole",
    "PutV2CoreEmployeesIdRequestGender",
    "PutV2CoreEmployeesIdRequestIdentifierType",
    "PutV2CoreEmployeesIdRequestRole",
]
