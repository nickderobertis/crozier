



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accept_invite_response import AcceptInviteResponse
    from .create_user_response import CreateUserResponse
    from .get_me_response import GetMeResponse
    from .get_user_response import GetUserResponse
    from .get_users_response import GetUsersResponse
    from .invite_response import InviteResponse
    from .update_me_response import UpdateMeResponse
    from .update_user_response import UpdateUserResponse
    from .update_users_response import UpdateUsersResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AcceptInviteResponse": ".accept_invite_response",
    "CreateUserResponse": ".create_user_response",
    "GetMeResponse": ".get_me_response",
    "GetUserResponse": ".get_user_response",
    "GetUsersResponse": ".get_users_response",
    "InviteResponse": ".invite_response",
    "UpdateMeResponse": ".update_me_response",
    "UpdateUserResponse": ".update_user_response",
    "UpdateUsersResponse": ".update_users_response",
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
    "AcceptInviteResponse",
    "CreateUserResponse",
    "GetMeResponse",
    "GetUserResponse",
    "GetUsersResponse",
    "InviteResponse",
    "UpdateMeResponse",
    "UpdateUserResponse",
    "UpdateUsersResponse",
]
