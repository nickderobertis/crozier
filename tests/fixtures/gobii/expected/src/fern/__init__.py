



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AgentDetail,
        AgentList,
        CancelTaskConflictResponse,
        CancelTaskResponse,
        InsufficientCreditsResponse,
        LifeStateEnum,
        PaginatedAgentListList,
        PaginatedPersistentAgentListList,
        PaginatedTaskListList,
        PatchedTaskDetail,
        PersistentAgentDetail,
        PersistentAgentList,
        PingResponse,
        StatusEnum,
        TaskDetail,
        TaskList,
        ValidationErrorResponse,
        WhitelistPolicyEnum,
    )
    from .errors import BadRequestError, ConflictError, PaymentRequiredError
    from . import agents_api, browser_use_tasks_api, utilities
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AgentDetail": ".types",
    "AgentList": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "CancelTaskConflictResponse": ".types",
    "CancelTaskResponse": ".types",
    "ConflictError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "InsufficientCreditsResponse": ".types",
    "LifeStateEnum": ".types",
    "PaginatedAgentListList": ".types",
    "PaginatedPersistentAgentListList": ".types",
    "PaginatedTaskListList": ".types",
    "PatchedTaskDetail": ".types",
    "PaymentRequiredError": ".errors",
    "PersistentAgentDetail": ".types",
    "PersistentAgentList": ".types",
    "PingResponse": ".types",
    "StatusEnum": ".types",
    "TaskDetail": ".types",
    "TaskList": ".types",
    "ValidationErrorResponse": ".types",
    "WhitelistPolicyEnum": ".types",
    "__version__": ".version",
    "agents_api": ".agents_api",
    "browser_use_tasks_api": ".browser_use_tasks_api",
    "utilities": ".utilities",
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
    "AsyncFernApi",
    "BadRequestError",
    "CancelTaskConflictResponse",
    "CancelTaskResponse",
    "ConflictError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "InsufficientCreditsResponse",
    "LifeStateEnum",
    "PaginatedAgentListList",
    "PaginatedPersistentAgentListList",
    "PaginatedTaskListList",
    "PatchedTaskDetail",
    "PaymentRequiredError",
    "PersistentAgentDetail",
    "PersistentAgentList",
    "PingResponse",
    "StatusEnum",
    "TaskDetail",
    "TaskList",
    "ValidationErrorResponse",
    "WhitelistPolicyEnum",
    "__version__",
    "agents_api",
    "browser_use_tasks_api",
    "utilities",
]
