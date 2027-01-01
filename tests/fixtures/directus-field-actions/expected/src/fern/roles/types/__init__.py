



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_role_response import CreateRoleResponse
    from .get_role_response import GetRoleResponse
    from .get_roles_response import GetRolesResponse
    from .update_role_response import UpdateRoleResponse
    from .update_roles_request_data import UpdateRolesRequestData
    from .update_roles_response import UpdateRolesResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreateRoleResponse": ".create_role_response",
    "GetRoleResponse": ".get_role_response",
    "GetRolesResponse": ".get_roles_response",
    "UpdateRoleResponse": ".update_role_response",
    "UpdateRolesRequestData": ".update_roles_request_data",
    "UpdateRolesResponse": ".update_roles_response",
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
    "CreateRoleResponse",
    "GetRoleResponse",
    "GetRolesResponse",
    "UpdateRoleResponse",
    "UpdateRolesRequestData",
    "UpdateRolesResponse",
]
