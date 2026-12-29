



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ConfigTraceEntry,
        Date,
        ElexisEvent,
        IdentifiedRunnable,
        InstanceStatus,
        LocalDateTime,
        LockInfo,
        LockInfo1,
        LockRequest,
        LockResponse,
        OwnerTaskNotification,
        State,
        Status,
        Stock,
        StockEntry,
        Task,
        TaskResult,
        TaskState,
        TaskTriggerType,
        TraceEntry,
        Type,
        User,
        VfsHandle,
    )
    from .errors import BadRequestError, ForbiddenError, PreconditionFailedError, UnauthorizedError
    from . import (
        entity_management,
        instance_service_v1,
        legacy,
        locks_service_v1,
        management,
        message_service_v1,
        stock_service_v1,
        task_service_v1,
        user,
        user_management,
        virtual_filesystem_service_v1,
    )
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "ConfigTraceEntry": ".types",
    "Date": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "ElexisEvent": ".types",
    "FernApi": ".client",
    "ForbiddenError": ".errors",
    "IdentifiedRunnable": ".types",
    "InstanceStatus": ".types",
    "LocalDateTime": ".types",
    "LockInfo": ".types",
    "LockInfo1": ".types",
    "LockRequest": ".types",
    "LockResponse": ".types",
    "OwnerTaskNotification": ".types",
    "PreconditionFailedError": ".errors",
    "State": ".types",
    "Status": ".types",
    "Stock": ".types",
    "StockEntry": ".types",
    "Task": ".types",
    "TaskResult": ".types",
    "TaskState": ".types",
    "TaskTriggerType": ".types",
    "TraceEntry": ".types",
    "Type": ".types",
    "UnauthorizedError": ".errors",
    "User": ".types",
    "VfsHandle": ".types",
    "__version__": ".version",
    "entity_management": ".entity_management",
    "instance_service_v1": ".instance_service_v1",
    "legacy": ".legacy",
    "locks_service_v1": ".locks_service_v1",
    "management": ".management",
    "message_service_v1": ".message_service_v1",
    "stock_service_v1": ".stock_service_v1",
    "task_service_v1": ".task_service_v1",
    "user": ".user",
    "user_management": ".user_management",
    "virtual_filesystem_service_v1": ".virtual_filesystem_service_v1",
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
    "AsyncFernApi",
    "BadRequestError",
    "ConfigTraceEntry",
    "Date",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "ElexisEvent",
    "FernApi",
    "ForbiddenError",
    "IdentifiedRunnable",
    "InstanceStatus",
    "LocalDateTime",
    "LockInfo",
    "LockInfo1",
    "LockRequest",
    "LockResponse",
    "OwnerTaskNotification",
    "PreconditionFailedError",
    "State",
    "Status",
    "Stock",
    "StockEntry",
    "Task",
    "TaskResult",
    "TaskState",
    "TaskTriggerType",
    "TraceEntry",
    "Type",
    "UnauthorizedError",
    "User",
    "VfsHandle",
    "__version__",
    "entity_management",
    "instance_service_v1",
    "legacy",
    "locks_service_v1",
    "management",
    "message_service_v1",
    "stock_service_v1",
    "task_service_v1",
    "user",
    "user_management",
    "virtual_filesystem_service_v1",
]
