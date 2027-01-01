



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .bad_request_error_body import BadRequestErrorBody
    from .chat import Chat
    from .conflict_error_body import ConflictErrorBody
    from .invitation import Invitation
    from .message import Message
    from .not_found_error_body import NotFoundErrorBody
    from .notification import Notification
    from .notification_type import NotificationType
    from .project import Project
    from .specialty import Specialty
    from .task import Task
    from .task_full import TaskFull
    from .task_status import TaskStatus
    from .task_tag import TaskTag
    from .team import Team
    from .team_member_role import TeamMemberRole
    from .team_member_with_role import TeamMemberWithRole
    from .team_member_with_team import TeamMemberWithTeam
    from .user import User
    from .user_gender import UserGender
_dynamic_imports: typing.Dict[str, str] = {
    "BadRequestErrorBody": ".bad_request_error_body",
    "Chat": ".chat",
    "ConflictErrorBody": ".conflict_error_body",
    "Invitation": ".invitation",
    "Message": ".message",
    "NotFoundErrorBody": ".not_found_error_body",
    "Notification": ".notification",
    "NotificationType": ".notification_type",
    "Project": ".project",
    "Specialty": ".specialty",
    "Task": ".task",
    "TaskFull": ".task_full",
    "TaskStatus": ".task_status",
    "TaskTag": ".task_tag",
    "Team": ".team",
    "TeamMemberRole": ".team_member_role",
    "TeamMemberWithRole": ".team_member_with_role",
    "TeamMemberWithTeam": ".team_member_with_team",
    "User": ".user",
    "UserGender": ".user_gender",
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
    "BadRequestErrorBody",
    "Chat",
    "ConflictErrorBody",
    "Invitation",
    "Message",
    "NotFoundErrorBody",
    "Notification",
    "NotificationType",
    "Project",
    "Specialty",
    "Task",
    "TaskFull",
    "TaskStatus",
    "TaskTag",
    "Team",
    "TeamMemberRole",
    "TeamMemberWithRole",
    "TeamMemberWithTeam",
    "User",
    "UserGender",
]
