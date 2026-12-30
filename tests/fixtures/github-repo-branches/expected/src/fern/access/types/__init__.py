



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_app_access_restrictions_request_body import AddAppAccessRestrictionsRequestBody
    from .add_app_access_restrictions_request_body_apps import AddAppAccessRestrictionsRequestBodyApps
    from .add_team_access_restrictions_request_body import AddTeamAccessRestrictionsRequestBody
    from .add_team_access_restrictions_request_body_teams import AddTeamAccessRestrictionsRequestBodyTeams
    from .add_user_access_restrictions_request_body import AddUserAccessRestrictionsRequestBody
    from .add_user_access_restrictions_request_body_users import AddUserAccessRestrictionsRequestBodyUsers
    from .remove_app_access_restrictions_request_body import RemoveAppAccessRestrictionsRequestBody
    from .remove_app_access_restrictions_request_body_apps import RemoveAppAccessRestrictionsRequestBodyApps
    from .remove_team_access_restrictions_request_body import RemoveTeamAccessRestrictionsRequestBody
    from .remove_team_access_restrictions_request_body_teams import RemoveTeamAccessRestrictionsRequestBodyTeams
    from .remove_user_access_restrictions_request_body import RemoveUserAccessRestrictionsRequestBody
    from .remove_user_access_restrictions_request_body_users import RemoveUserAccessRestrictionsRequestBodyUsers
    from .set_app_access_restrictions_request_body import SetAppAccessRestrictionsRequestBody
    from .set_app_access_restrictions_request_body_apps import SetAppAccessRestrictionsRequestBodyApps
    from .set_team_access_restrictions_request_body import SetTeamAccessRestrictionsRequestBody
    from .set_team_access_restrictions_request_body_teams import SetTeamAccessRestrictionsRequestBodyTeams
    from .set_user_access_restrictions_request_body import SetUserAccessRestrictionsRequestBody
    from .set_user_access_restrictions_request_body_users import SetUserAccessRestrictionsRequestBodyUsers
_dynamic_imports: typing.Dict[str, str] = {
    "AddAppAccessRestrictionsRequestBody": ".add_app_access_restrictions_request_body",
    "AddAppAccessRestrictionsRequestBodyApps": ".add_app_access_restrictions_request_body_apps",
    "AddTeamAccessRestrictionsRequestBody": ".add_team_access_restrictions_request_body",
    "AddTeamAccessRestrictionsRequestBodyTeams": ".add_team_access_restrictions_request_body_teams",
    "AddUserAccessRestrictionsRequestBody": ".add_user_access_restrictions_request_body",
    "AddUserAccessRestrictionsRequestBodyUsers": ".add_user_access_restrictions_request_body_users",
    "RemoveAppAccessRestrictionsRequestBody": ".remove_app_access_restrictions_request_body",
    "RemoveAppAccessRestrictionsRequestBodyApps": ".remove_app_access_restrictions_request_body_apps",
    "RemoveTeamAccessRestrictionsRequestBody": ".remove_team_access_restrictions_request_body",
    "RemoveTeamAccessRestrictionsRequestBodyTeams": ".remove_team_access_restrictions_request_body_teams",
    "RemoveUserAccessRestrictionsRequestBody": ".remove_user_access_restrictions_request_body",
    "RemoveUserAccessRestrictionsRequestBodyUsers": ".remove_user_access_restrictions_request_body_users",
    "SetAppAccessRestrictionsRequestBody": ".set_app_access_restrictions_request_body",
    "SetAppAccessRestrictionsRequestBodyApps": ".set_app_access_restrictions_request_body_apps",
    "SetTeamAccessRestrictionsRequestBody": ".set_team_access_restrictions_request_body",
    "SetTeamAccessRestrictionsRequestBodyTeams": ".set_team_access_restrictions_request_body_teams",
    "SetUserAccessRestrictionsRequestBody": ".set_user_access_restrictions_request_body",
    "SetUserAccessRestrictionsRequestBodyUsers": ".set_user_access_restrictions_request_body_users",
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
