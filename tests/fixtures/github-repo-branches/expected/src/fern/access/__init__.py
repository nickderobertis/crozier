



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AddAppAccessRestrictionsRequestBody,
        AddAppAccessRestrictionsRequestBodyApps,
        AddTeamAccessRestrictionsRequestBody,
        AddTeamAccessRestrictionsRequestBodyTeams,
        AddUserAccessRestrictionsRequestBody,
        AddUserAccessRestrictionsRequestBodyUsers,
        RemoveAppAccessRestrictionsRequestBody,
        RemoveAppAccessRestrictionsRequestBodyApps,
        RemoveTeamAccessRestrictionsRequestBody,
        RemoveTeamAccessRestrictionsRequestBodyTeams,
        RemoveUserAccessRestrictionsRequestBody,
        RemoveUserAccessRestrictionsRequestBodyUsers,
        SetAppAccessRestrictionsRequestBody,
        SetAppAccessRestrictionsRequestBodyApps,
        SetTeamAccessRestrictionsRequestBody,
        SetTeamAccessRestrictionsRequestBodyTeams,
        SetUserAccessRestrictionsRequestBody,
        SetUserAccessRestrictionsRequestBodyUsers,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "AddAppAccessRestrictionsRequestBody": ".types",
    "AddAppAccessRestrictionsRequestBodyApps": ".types",
    "AddTeamAccessRestrictionsRequestBody": ".types",
    "AddTeamAccessRestrictionsRequestBodyTeams": ".types",
    "AddUserAccessRestrictionsRequestBody": ".types",
    "AddUserAccessRestrictionsRequestBodyUsers": ".types",
    "RemoveAppAccessRestrictionsRequestBody": ".types",
    "RemoveAppAccessRestrictionsRequestBodyApps": ".types",
    "RemoveTeamAccessRestrictionsRequestBody": ".types",
    "RemoveTeamAccessRestrictionsRequestBodyTeams": ".types",
    "RemoveUserAccessRestrictionsRequestBody": ".types",
    "RemoveUserAccessRestrictionsRequestBodyUsers": ".types",
    "SetAppAccessRestrictionsRequestBody": ".types",
    "SetAppAccessRestrictionsRequestBodyApps": ".types",
    "SetTeamAccessRestrictionsRequestBody": ".types",
    "SetTeamAccessRestrictionsRequestBodyTeams": ".types",
    "SetUserAccessRestrictionsRequestBody": ".types",
    "SetUserAccessRestrictionsRequestBodyUsers": ".types",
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
    "AddAppAccessRestrictionsRequestBody",
    "AddAppAccessRestrictionsRequestBodyApps",
    "AddTeamAccessRestrictionsRequestBody",
    "AddTeamAccessRestrictionsRequestBodyTeams",
    "AddUserAccessRestrictionsRequestBody",
    "AddUserAccessRestrictionsRequestBodyUsers",
    "RemoveAppAccessRestrictionsRequestBody",
    "RemoveAppAccessRestrictionsRequestBodyApps",
    "RemoveTeamAccessRestrictionsRequestBody",
    "RemoveTeamAccessRestrictionsRequestBodyTeams",
    "RemoveUserAccessRestrictionsRequestBody",
    "RemoveUserAccessRestrictionsRequestBodyUsers",
    "SetAppAccessRestrictionsRequestBody",
    "SetAppAccessRestrictionsRequestBodyApps",
    "SetTeamAccessRestrictionsRequestBody",
    "SetTeamAccessRestrictionsRequestBodyTeams",
    "SetUserAccessRestrictionsRequestBody",
    "SetUserAccessRestrictionsRequestBodyUsers",
]
