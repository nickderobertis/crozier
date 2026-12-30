



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .agent_detail import AgentDetail
    from .agent_list import AgentList
    from .cancel_task_conflict_response import CancelTaskConflictResponse
    from .cancel_task_response import CancelTaskResponse
    from .insufficient_credits_response import InsufficientCreditsResponse
    from .life_state_enum import LifeStateEnum
    from .paginated_agent_list_list import PaginatedAgentListList
    from .paginated_persistent_agent_list_list import PaginatedPersistentAgentListList
    from .paginated_task_list_list import PaginatedTaskListList
    from .patched_task_detail import PatchedTaskDetail
    from .persistent_agent_detail import PersistentAgentDetail
    from .persistent_agent_list import PersistentAgentList
    from .ping_response import PingResponse
    from .status_enum import StatusEnum
    from .task_detail import TaskDetail
    from .task_list import TaskList
    from .validation_error_response import ValidationErrorResponse
    from .whitelist_policy_enum import WhitelistPolicyEnum
_dynamic_imports: typing.Dict[str, str] = {
    "AgentDetail": ".agent_detail",
    "AgentList": ".agent_list",
    "CancelTaskConflictResponse": ".cancel_task_conflict_response",
    "CancelTaskResponse": ".cancel_task_response",
    "InsufficientCreditsResponse": ".insufficient_credits_response",
    "LifeStateEnum": ".life_state_enum",
    "PaginatedAgentListList": ".paginated_agent_list_list",
    "PaginatedPersistentAgentListList": ".paginated_persistent_agent_list_list",
    "PaginatedTaskListList": ".paginated_task_list_list",
    "PatchedTaskDetail": ".patched_task_detail",
    "PersistentAgentDetail": ".persistent_agent_detail",
    "PersistentAgentList": ".persistent_agent_list",
    "PingResponse": ".ping_response",
    "StatusEnum": ".status_enum",
    "TaskDetail": ".task_detail",
    "TaskList": ".task_list",
    "ValidationErrorResponse": ".validation_error_response",
    "WhitelistPolicyEnum": ".whitelist_policy_enum",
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
    "AgentDetail",
    "AgentList",
    "CancelTaskConflictResponse",
    "CancelTaskResponse",
    "InsufficientCreditsResponse",
    "LifeStateEnum",
    "PaginatedAgentListList",
    "PaginatedPersistentAgentListList",
    "PaginatedTaskListList",
    "PatchedTaskDetail",
    "PersistentAgentDetail",
    "PersistentAgentList",
    "PingResponse",
    "StatusEnum",
    "TaskDetail",
    "TaskList",
    "ValidationErrorResponse",
    "WhitelistPolicyEnum",
]
