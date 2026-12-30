



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .projects_find_by_id_response import ProjectsFindByIdResponse
    from .projects_find_project_history_by_id_response import ProjectsFindProjectHistoryByIdResponse
    from .projects_find_project_history_by_id_response_changes_item import (
        ProjectsFindProjectHistoryByIdResponseChangesItem,
    )
    from .projects_list_response import ProjectsListResponse
    from .projects_list_response_projects_item import ProjectsListResponseProjectsItem
    from .projects_update_response import ProjectsUpdateResponse
_dynamic_imports: typing.Dict[str, str] = {
    "ProjectsFindByIdResponse": ".projects_find_by_id_response",
    "ProjectsFindProjectHistoryByIdResponse": ".projects_find_project_history_by_id_response",
    "ProjectsFindProjectHistoryByIdResponseChangesItem": ".projects_find_project_history_by_id_response_changes_item",
    "ProjectsListResponse": ".projects_list_response",
    "ProjectsListResponseProjectsItem": ".projects_list_response_projects_item",
    "ProjectsUpdateResponse": ".projects_update_response",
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
    "ProjectsFindByIdResponse",
    "ProjectsFindProjectHistoryByIdResponse",
    "ProjectsFindProjectHistoryByIdResponseChangesItem",
    "ProjectsListResponse",
    "ProjectsListResponseProjectsItem",
    "ProjectsUpdateResponse",
]
