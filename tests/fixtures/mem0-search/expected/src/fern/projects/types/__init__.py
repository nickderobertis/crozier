



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .add_project_member_response import AddProjectMemberResponse
    from .create_project_response import CreateProjectResponse
    from .delete_project_response import DeleteProjectResponse
    from .get_project_members_response import GetProjectMembersResponse
    from .get_project_members_response_members_item import GetProjectMembersResponseMembersItem
    from .get_project_response import GetProjectResponse
    from .get_project_response_members_item import GetProjectResponseMembersItem
    from .get_projects_response_item import GetProjectsResponseItem
    from .get_projects_response_item_members_item import GetProjectsResponseItemMembersItem
    from .update_project_member_response import UpdateProjectMemberResponse
    from .update_project_response import UpdateProjectResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AddProjectMemberResponse": ".add_project_member_response",
    "CreateProjectResponse": ".create_project_response",
    "DeleteProjectResponse": ".delete_project_response",
    "GetProjectMembersResponse": ".get_project_members_response",
    "GetProjectMembersResponseMembersItem": ".get_project_members_response_members_item",
    "GetProjectResponse": ".get_project_response",
    "GetProjectResponseMembersItem": ".get_project_response_members_item",
    "GetProjectsResponseItem": ".get_projects_response_item",
    "GetProjectsResponseItemMembersItem": ".get_projects_response_item_members_item",
    "UpdateProjectMemberResponse": ".update_project_member_response",
    "UpdateProjectResponse": ".update_project_response",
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
    "AddProjectMemberResponse",
    "CreateProjectResponse",
    "DeleteProjectResponse",
    "GetProjectMembersResponse",
    "GetProjectMembersResponseMembersItem",
    "GetProjectResponse",
    "GetProjectResponseMembersItem",
    "GetProjectsResponseItem",
    "GetProjectsResponseItemMembersItem",
    "UpdateProjectMemberResponse",
    "UpdateProjectResponse",
]
