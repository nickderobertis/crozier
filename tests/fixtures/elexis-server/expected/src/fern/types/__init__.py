



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .config_trace_entry import ConfigTraceEntry
    from .date import Date
    from .elexis_event import ElexisEvent
    from .identified_runnable import IdentifiedRunnable
    from .instance_status import InstanceStatus
    from .local_date_time import LocalDateTime
    from .lock_info import LockInfo
    from .lock_info1 import LockInfo1
    from .lock_request import LockRequest
    from .lock_response import LockResponse
    from .owner_task_notification import OwnerTaskNotification
    from .state import State
    from .status import Status
    from .stock import Stock
    from .stock_entry import StockEntry
    from .task import Task
    from .task_result import TaskResult
    from .task_state import TaskState
    from .task_trigger_type import TaskTriggerType
    from .trace_entry import TraceEntry
    from .type import Type
    from .user import User
    from .vfs_handle import VfsHandle
_dynamic_imports: typing.Dict[str, str] = {
    "ConfigTraceEntry": ".config_trace_entry",
    "Date": ".date",
    "ElexisEvent": ".elexis_event",
    "IdentifiedRunnable": ".identified_runnable",
    "InstanceStatus": ".instance_status",
    "LocalDateTime": ".local_date_time",
    "LockInfo": ".lock_info",
    "LockInfo1": ".lock_info1",
    "LockRequest": ".lock_request",
    "LockResponse": ".lock_response",
    "OwnerTaskNotification": ".owner_task_notification",
    "State": ".state",
    "Status": ".status",
    "Stock": ".stock",
    "StockEntry": ".stock_entry",
    "Task": ".task",
    "TaskResult": ".task_result",
    "TaskState": ".task_state",
    "TaskTriggerType": ".task_trigger_type",
    "TraceEntry": ".trace_entry",
    "Type": ".type",
    "User": ".user",
    "VfsHandle": ".vfs_handle",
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
    "ConfigTraceEntry",
    "Date",
    "ElexisEvent",
    "IdentifiedRunnable",
    "InstanceStatus",
    "LocalDateTime",
    "LockInfo",
    "LockInfo1",
    "LockRequest",
    "LockResponse",
    "OwnerTaskNotification",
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
    "User",
    "VfsHandle",
]
