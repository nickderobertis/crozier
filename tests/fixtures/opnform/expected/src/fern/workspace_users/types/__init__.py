



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_open_workspaces_workspace_id_invites_invite_id_cancel_response import (
        DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse,
    )
    from .delete_open_workspaces_workspace_id_users_user_id_remove_response import (
        DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse,
    )
    from .post_open_workspaces_workspace_id_invites_invite_id_resend_response import (
        PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse,
    )
    from .post_open_workspaces_workspace_id_users_add_request_role import (
        PostOpenWorkspacesWorkspaceIdUsersAddRequestRole,
    )
    from .put_open_workspaces_workspace_id_users_user_id_update_role_request_role import (
        PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse": ".delete_open_workspaces_workspace_id_invites_invite_id_cancel_response",
    "DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse": ".delete_open_workspaces_workspace_id_users_user_id_remove_response",
    "PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse": ".post_open_workspaces_workspace_id_invites_invite_id_resend_response",
    "PostOpenWorkspacesWorkspaceIdUsersAddRequestRole": ".post_open_workspaces_workspace_id_users_add_request_role",
    "PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole": ".put_open_workspaces_workspace_id_users_user_id_update_role_request_role",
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
    "DeleteOpenWorkspacesWorkspaceIdInvitesInviteIdCancelResponse",
    "DeleteOpenWorkspacesWorkspaceIdUsersUserIdRemoveResponse",
    "PostOpenWorkspacesWorkspaceIdInvitesInviteIdResendResponse",
    "PostOpenWorkspacesWorkspaceIdUsersAddRequestRole",
    "PutOpenWorkspacesWorkspaceIdUsersUserIdUpdateRoleRequestRole",
]
